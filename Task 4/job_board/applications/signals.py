from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Application


@receiver(post_save, sender=Application)
def application_status_changed(sender, instance, created, **kwargs):
    """
    Signal handler for application status changes
    Can be extended to send notifications to candidates/employers
    """
    if created:
        # New application submitted
        print(f"New application: {instance.candidate.full_name} applied for {instance.job.title}")
        # TODO: Send email notification to employer
    else:
        # Application status updated
        if instance.status != 'PENDING':
            print(f"Application status changed to {instance.status} for {instance.candidate.full_name}")
            # TODO: Send email notification to candidate
