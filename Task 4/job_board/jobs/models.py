from django.db import models
from employers.models import Employer
from django.core.validators import MinValueValidator, MaxValueValidator


class Job(models.Model):
    """
    Job listing model
    """
    JOB_TYPE_CHOICES = [
        ('FT', 'Full Time'),
        ('PT', 'Part Time'),
        ('CONTRACT', 'Contract'),
        ('TEMP', 'Temporary'),
        ('INTERN', 'Internship'),
        ('REMOTE', 'Remote'),
    ]
    
    EXPERIENCE_LEVEL_CHOICES = [
        ('ENTRY', 'Entry Level'),
        ('MID', 'Mid Level'),
        ('SENIOR', 'Senior Level'),
        ('LEAD', 'Lead/Manager'),
        ('EXEC', 'Executive'),
    ]
    
    employer = models.ForeignKey(Employer, on_delete=models.CASCADE, related_name='job_listings')
    
    # Job Details
    title = models.CharField(max_length=200)
    description = models.TextField()
    requirements = models.TextField(help_text="Job requirements and qualifications")
    responsibilities = models.TextField(help_text="Job responsibilities and duties")
    
    # Job Type and Level
    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='FT')
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVEL_CHOICES, default='MID')
    
    # Salary
    salary_min = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    salary_max = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    salary_currency = models.CharField(max_length=3, default='USD')
    salary_period = models.CharField(max_length=20, default='yearly', help_text="e.g., yearly, monthly, hourly")
    
    # Location
    location = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, default='USA')
    is_remote = models.BooleanField(default=False)
    
    # Additional Info
    skills_required = models.TextField(blank=True, help_text="Comma-separated list of skills")
    benefits = models.TextField(blank=True)
    
    # Status and Dates
    is_active = models.BooleanField(default=True)
    posted_date = models.DateTimeField(auto_now_add=True)
    application_deadline = models.DateField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Vacancies
    vacancies = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1)])
    
    class Meta:
        ordering = ['-posted_date']
        verbose_name = 'Job Listing'
        verbose_name_plural = 'Job Listings'
        indexes = [
            models.Index(fields=['-posted_date']),
            models.Index(fields=['is_active']),
            models.Index(fields=['job_type']),
            models.Index(fields=['experience_level']),
        ]
    
    def __str__(self):
        return f"{self.title} at {self.employer.company_name}"
    
    @property
    def applications_count(self):
        """Get total number of applications for this job"""
        return self.applications.count()
    
    @property
    def is_expired(self):
        """Check if application deadline has passed"""
        if self.application_deadline:
            from django.utils import timezone
            return timezone.now().date() > self.application_deadline
        return False
