from django.contrib import admin
from .models import Employer


@admin.register(Employer)
class EmployerAdmin(admin.ModelAdmin):
    """Admin interface for Employer model"""
    list_display = ['company_name', 'industry', 'contact_email', 'verified', 'created_at', 'total_jobs_posted']
    list_filter = ['industry', 'verified', 'created_at', 'country']
    search_fields = ['company_name', 'description', 'contact_email', 'city']
    readonly_fields = ['created_at', 'updated_at', 'total_jobs_posted', 'active_jobs']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user',)
        }),
        ('Company Information', {
            'fields': ('company_name', 'description', 'industry', 'company_size', 'logo', 'verified')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'contact_phone', 'website')
        }),
        ('Address', {
            'fields': ('address', 'city', 'state', 'country', 'postal_code')
        }),
        ('Statistics', {
            'fields': ('total_jobs_posted', 'active_jobs')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def total_jobs_posted(self, obj):
        return obj.total_jobs_posted
    total_jobs_posted.short_description = 'Total Jobs'
    
    def active_jobs(self, obj):
        return obj.active_jobs
    active_jobs.short_description = 'Active Jobs'
