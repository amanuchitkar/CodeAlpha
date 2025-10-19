from django.contrib import admin
from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    """Admin interface for Job model"""
    list_display = ['title', 'employer', 'job_type', 'experience_level', 'location', 'is_active', 'posted_date', 'applications_count']
    list_filter = ['job_type', 'experience_level', 'is_active', 'is_remote', 'posted_date', 'country']
    search_fields = ['title', 'description', 'skills_required', 'employer__company_name']
    readonly_fields = ['posted_date', 'updated_at', 'applications_count', 'is_expired']
    date_hierarchy = 'posted_date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('employer', 'title', 'description')
        }),
        ('Job Details', {
            'fields': ('requirements', 'responsibilities', 'job_type', 'experience_level', 'skills_required', 'benefits')
        }),
        ('Salary Information', {
            'fields': ('salary_min', 'salary_max', 'salary_currency', 'salary_period')
        }),
        ('Location', {
            'fields': ('location', 'city', 'state', 'country', 'is_remote')
        }),
        ('Status and Dates', {
            'fields': ('is_active', 'posted_date', 'application_deadline', 'updated_at', 'is_expired')
        }),
        ('Additional Info', {
            'fields': ('vacancies', 'applications_count')
        }),
    )
    
    def applications_count(self, obj):
        return obj.applications_count
    applications_count.short_description = 'Applications'
    
    actions = ['activate_jobs', 'deactivate_jobs']
    
    def activate_jobs(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} job(s) were successfully activated.')
    activate_jobs.short_description = 'Activate selected jobs'
    
    def deactivate_jobs(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} job(s) were successfully deactivated.')
    deactivate_jobs.short_description = 'Deactivate selected jobs'
