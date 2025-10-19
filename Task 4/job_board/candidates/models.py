from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator


class Candidate(models.Model):
    """
    Candidate model representing job seekers
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='candidate_profile')
    
    # Personal Information
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    
    # Professional Information
    headline = models.CharField(max_length=200, blank=True, help_text="Professional headline/title")
    summary = models.TextField(blank=True, help_text="Professional summary/bio")
    skills = models.TextField(help_text="Comma-separated list of skills")
    experience_years = models.PositiveIntegerField(default=0, help_text="Total years of experience")
    
    # Education
    education = models.TextField(blank=True, help_text="Educational background")
    
    # Resume
    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'doc', 'docx'])]
    )
    
    # Portfolio
    portfolio_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    
    # Location
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, default='USA')
    
    # Preferences
    desired_job_type = models.CharField(max_length=100, blank=True)
    desired_salary_min = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    willing_to_relocate = models.BooleanField(default=False)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Candidate'
        verbose_name_plural = 'Candidates'
    
    def __str__(self):
        return self.full_name
    
    @property
    def applications_count(self):
        """Get total number of applications submitted"""
        return self.applications.count()
    
    @property
    def has_resume(self):
        """Check if candidate has uploaded a resume"""
        return bool(self.resume)
