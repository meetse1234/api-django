from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_event_created_email(event_id, organizer_email):
    """
    Asynchronous task that sends an email when an event is created.
    For assignment, email backend can be console backend.
    """
    from .models import Event  # local import to avoid circular dependencies
    try:
        event = Event.objects.get(id=event_id)
    except Event.DoesNotExist:
        return

    subject = f"Your event '{event.title}' has been created"
    message = (
        f"Event details:\n"
        f"Location: {event.location}\n"
        f"From: {event.start_time}\n"
        f"To: {event.end_time}\n"
    )

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [organizer_email],
        fail_silently=True,
    )
