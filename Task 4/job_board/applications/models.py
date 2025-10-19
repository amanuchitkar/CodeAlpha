from django.db import models
from jobs.models import Job
from candidates.models import Candidate


class Application(models.Model):
    """
    Job Application model
    """
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('REVIEWED', 'Reviewed'),
        ('SHORTLISTED', 'Shortlisted'),
        ('INTERVIEW', 'Interview Scheduled'),
        ('OFFERED', 'Offer Extended'),
        ('ACCEPTED', 'Accepted'),
        ('REJECTED', 'Rejected'),
        ('WITHDRAWN', 'Withdrawn'),
    ]
    
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='applications')
    
    # Application Details
    cover_letter = models.TextField(blank=True)
    expected_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    available_from = models.DateField(null=True, blank=True)
    
    # Status
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    
    # Employer Notes
    employer_notes = models.TextField(blank=True, help_text="Internal notes from employer")
    
    # Timestamps
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-applied_at']
        verbose_name = 'Job Application'
        verbose_name_plural = 'Job Applications'
        unique_together = ['job', 'candidate']  # Prevent duplicate applications
        indexes = [
            models.Index(fields=['-applied_at']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f"{self.candidate.full_name} - {self.job.title}"
    
    @property
    def employer(self):
        """Get the employer for this application"""
        return self.job.employer
    
    def save(self, *args, **kwargs):
        # Auto-update reviewed_at when status changes from PENDING
        if self.pk:
            old_application = Application.objects.get(pk=self.pk)
            if old_application.status == 'PENDING' and self.status != 'PENDING':
                from django.utils import timezone
                self.reviewed_at = timezone.now()
        super().save(*args, **kwargs)
