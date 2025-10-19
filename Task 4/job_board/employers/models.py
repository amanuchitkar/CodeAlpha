from django.db import models
from django.contrib.auth.models import User
from django.core.validators import URLValidator


class Employer(models.Model):
    """
    Employer model representing companies posting jobs
    """
    INDUSTRY_CHOICES = [
        ('IT', 'Information Technology'),
        ('FIN', 'Finance'),
        ('HEALTH', 'Healthcare'),
        ('EDU', 'Education'),
        ('RETAIL', 'Retail'),
        ('MFG', 'Manufacturing'),
        ('CONS', 'Construction'),
        ('HOSP', 'Hospitality'),
        ('OTHER', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employer_profile')
    company_name = models.CharField(max_length=200, unique=True)
    description = models.TextField(blank=True)
    industry = models.CharField(max_length=20, choices=INDUSTRY_CHOICES, default='OTHER')
    website = models.URLField(blank=True, validators=[URLValidator()])
    company_size = models.CharField(max_length=50, blank=True, help_text="e.g., 1-10, 11-50, 51-200, 201-500, 501+")
    
    # Contact Information
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20, blank=True)
    
    # Address
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, default='USA')
    postal_code = models.CharField(max_length=20, blank=True)
    
    # Logo
    logo = models.ImageField(upload_to='employer_logos/', blank=True, null=True)
    
    # Metadata
    verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Employer'
        verbose_name_plural = 'Employers'
    
    def __str__(self):
        return self.company_name
    
    @property
    def total_jobs_posted(self):
        """Get total number of jobs posted by this employer"""
        return self.job_listings.count()
    
    @property
    def active_jobs(self):
        """Get count of active job listings"""
        return self.job_listings.filter(is_active=True).count()
