from django.contrib import admin
from django.utils.html import format_html
from .models import Application


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    """Admin interface for Application model"""
    list_display = [
        'candidate_name', 'job_title', 'employer_name', 
        'status_badge', 'applied_at', 'reviewed_at'
    ]
    list_filter = ['status', 'applied_at', 'job__job_type', 'job__experience_level']
    search_fields = [
        'candidate__full_name', 'job__title', 
        'job__employer__company_name', 'cover_letter'
    ]
    readonly_fields = ['applied_at', 'updated_at', 'reviewed_at']
    date_hierarchy = 'applied_at'
    
    fieldsets = (
        ('Application Details', {
            'fields': ('job', 'candidate', 'status')
        }),
        ('Candidate Information', {
            'fields': ('cover_letter', 'expected_salary', 'available_from')
        }),
        ('Employer Information', {
            'fields': ('employer_notes',)
        }),
        ('Timestamps', {
            'fields': ('applied_at', 'updated_at', 'reviewed_at'),
            'classes': ('collapse',)
        }),
    )
    
    def candidate_name(self, obj):
        return obj.candidate.full_name
    candidate_name.short_description = 'Candidate'
    candidate_name.admin_order_field = 'candidate__full_name'
    
    def job_title(self, obj):
        return obj.job.title
    job_title.short_description = 'Job'
    job_title.admin_order_field = 'job__title'
    
    def employer_name(self, obj):
        return obj.job.employer.company_name
    employer_name.short_description = 'Employer'
    employer_name.admin_order_field = 'job__employer__company_name'
    
    def status_badge(self, obj):
        colors = {
            'PENDING': '#FFA500',
            'REVIEWED': '#87CEEB',
            'SHORTLISTED': '#32CD32',
            'INTERVIEW': '#4169E1',
            'OFFERED': '#FFD700',
            'ACCEPTED': '#228B22',
            'REJECTED': '#DC143C',
            'WITHDRAWN': '#808080',
        }
        color = colors.get(obj.status, '#000000')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; border-radius: 3px;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'
    status_badge.admin_order_field = 'status'
    
    actions = ['mark_as_reviewed', 'mark_as_shortlisted', 'mark_as_rejected']
    
    def mark_as_reviewed(self, request, queryset):
        updated = queryset.update(status='REVIEWED')
        self.message_user(request, f'{updated} application(s) marked as reviewed.')
    mark_as_reviewed.short_description = 'Mark as Reviewed'
    
    def mark_as_shortlisted(self, request, queryset):
        updated = queryset.update(status='SHORTLISTED')
        self.message_user(request, f'{updated} application(s) marked as shortlisted.')
    mark_as_shortlisted.short_description = 'Mark as Shortlisted'
    
    def mark_as_rejected(self, request, queryset):
        updated = queryset.update(status='REJECTED')
        self.message_user(request, f'{updated} application(s) marked as rejected.')
    mark_as_rejected.short_description = 'Mark as Rejected'
