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

        if serializer.is_valid():
            # Save the message once, before attempting to send email.
            contact_message = serializer.save()

            recipient = getattr(settings, "CONTACT_NOTIFICATION_EMAIL", "")

            if recipient:
                try:
                    send_mail(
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
                except Exception:
                    logger.exception(
                        "Contact message %s was saved, but its notification email failed.",
                        contact_message.pk,
                    )

            return Response(
                {"message": "Your message has been sent successfully!"},
                status=status.HTTP_201_CREATED,
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST,
        )