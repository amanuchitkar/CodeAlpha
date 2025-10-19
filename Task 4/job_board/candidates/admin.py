from django.contrib import admin
from .models import Candidate


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    """Admin interface for Candidate model"""
    list_display = ['full_name', 'phone', 'experience_years', 'city', 'country', 'has_resume', 'created_at', 'applications_count']
    list_filter = ['experience_years', 'willing_to_relocate', 'created_at', 'country']
    search_fields = ['full_name', 'headline', 'skills', 'user__email', 'user__username']
    readonly_fields = ['created_at', 'updated_at', 'applications_count', 'has_resume']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Personal Information', {
            'fields': ('full_name', 'phone')
        }),
        ('Professional Information', {
            'fields': ('headline', 'summary', 'skills', 'experience_years', 'education')
        }),
        ('Resume & Portfolio', {
            'fields': ('resume', 'portfolio_url', 'linkedin_url', 'github_url', 'has_resume')
        }),
        ('Location', {
            'fields': ('city', 'state', 'country')
        }),
        ('Preferences', {
            'fields': ('desired_job_type', 'desired_salary_min', 'willing_to_relocate')
        }),
        ('Statistics', {
            'fields': ('applications_count',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def applications_count(self, obj):
        return obj.applications_count
    applications_count.short_description = 'Applications'
