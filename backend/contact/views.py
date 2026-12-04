import json
import logging
from urllib.error import HTTPError, URLError
from urllib.request import Request as URLRequest, urlopen

from django.conf import settings
from django.core.mail import send_mail
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from .serializers import ContactMessageSerializer

logger = logging.getLogger(__name__)


def send_contact_notification(contact_message, recipient):
    """
    Send a contact notification using Resend's HTTPS API or SMTP.

    Resend uses HTTPS (port 443), which is suitable for Render Free.
    SMTP is retained for deployments that permit outbound SMTP.
    """
    subject = f"New portfolio contact message: {contact_message.subject}"
    message = (
        f"From: {contact_message.name} <{contact_message.email}>\n"
        f"Subject: {contact_message.subject}\n\n"
        f"{contact_message.message}"
    )

    if settings.EMAIL_PROVIDER == "resend":
        api_key = getattr(settings, "RESEND_API_KEY", "").strip()
        from_email = getattr(settings, "RESEND_FROM_EMAIL", "").strip()

        if not api_key or not from_email:
            logger.warning(
                "Contact message %s was saved, but Resend is not fully configured.",
                contact_message.pk,
            )
            return "not_configured"

        payload = {
            "from": from_email,
            "to": [recipient],
            "reply_to": contact_message.email,
            "subject": subject,
            "text": message,
        }

        request = URLRequest(
            "https://api.resend.com/emails",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "TreesaPortfolioContactMailer/1.0",
            },
            method="POST",
        )

        try:
            with urlopen(request, timeout=20) as response:
                if response.status in (200, 201):
                    return "accepted"

                logger.warning(
                    "Resend returned HTTP %s for contact message %s.",
                    response.status,
                    contact_message.pk,
                )
                return "failed"

        except HTTPError as exc:
            error_body = exc.read().decode("utf-8", errors="replace")
            logger.error(
                "Resend rejected notification for contact message %s. "
                "HTTP status: %s. Response: %s",
                contact_message.pk,
                exc.code,
                error_body,
            )
            return "failed"
        except (URLError, TimeoutError, OSError):
            logger.exception(
                "Resend request failed for contact message %s.",
                contact_message.pk,
            )
            return "failed"

    if settings.EMAIL_PROVIDER == "smtp":
        try:
            sent_count = send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[recipient],
                fail_silently=False,
            )
            return "accepted" if sent_count == 1 else "failed"
        except Exception:
            logger.exception(
                "SMTP notification failed for contact message %s.",
                contact_message.pk,
            )
            return "failed"

    if settings.EMAIL_PROVIDER == "console":
        logger.info(
            "Contact message %s was saved; email provider is console only.",
            contact_message.pk,
        )
        return "console"

    logger.error(
        "Unsupported EMAIL_PROVIDER '%s'. Contact message %s was saved.",
        settings.EMAIL_PROVIDER,
        contact_message.pk,
    )
    return "not_configured"


class ContactMessageView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        # Save first so a temporary email outage never loses the message.
        contact_message = serializer.save()
        recipient = getattr(
            settings,
            "CONTACT_NOTIFICATION_EMAIL",
            "",
        ).strip()

        if recipient:
            notification_status = send_contact_notification(
                contact_message,
                recipient,
            )
        else:
            notification_status = "not_configured"
            logger.warning(
                "Contact message %s was saved, but CONTACT_NOTIFICATION_EMAIL is not configured.",
                contact_message.pk,
            )

        return Response(
            {
                "message": "Your message has been received and saved successfully.",
                "email_notification": notification_status,
            },
            status=status.HTTP_201_CREATED,
        )
