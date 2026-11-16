from django.core.mail import send_mail
from django.conf import settings
from .models import Notification


def create_notification(receiver, message, link=""):

    # Save notification in database
    Notification.objects.create(
        receiver=receiver,
        message=message,
        link=link
    )

    # Send email notification
    if receiver.email:
        send_mail(
            subject="New Notification - Pet Rescue",
            message=message,
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=[receiver.email],
            fail_silently=True,
        )

        