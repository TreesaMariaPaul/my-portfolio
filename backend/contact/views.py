import logging

from django.conf import settings
from django.core.mail import send_mail
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from .serializers import ContactMessageSerializer

logger = logging.getLogger(__name__)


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
        recipient = getattr(settings, "CONTACT_NOTIFICATION_EMAIL", "").strip()
        notification_status = "not_configured"

        if not recipient:
            logger.warning(
                "Contact message %s was saved, but CONTACT_NOTIFICATION_EMAIL is not configured.",
                contact_message.pk,
            )
        elif settings.EMAIL_BACKEND == "django.core.mail.backends.console.EmailBackend":
            # The console backend is for local development and does not send real email.
            notification_status = "console"
            logger.info(
                "Contact message %s was saved; email used the local console backend.",
                contact_message.pk,
            )
        else:
            try:
                sent_count = send_mail(
                    subject=(
                        "New portfolio contact message: "
                        f"{contact_message.subject}"
                    ),
                    message=(
                        f"From: {contact_message.name} "
                        f"<{contact_message.email}>\n"
                        f"Subject: {contact_message.subject}\n\n"
                        f"{contact_message.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[recipient],
                    fail_silently=False,
                )

                if sent_count == 1:
                    notification_status = "sent"
                else:
                    notification_status = "failed"
                    logger.warning(
                        "Contact message %s was saved, but the email backend did not confirm delivery.",
                        contact_message.pk,
                    )
            except Exception:
                notification_status = "failed"
                logger.exception(
                    "Contact message %s was saved, but its notification email failed.",
                    contact_message.pk,
                )

        return Response(
            {
                "message": "Your message has been received and saved successfully.",
                "email_notification": notification_status,
            },
            status=status.HTTP_201_CREATED,
        )
