from django_filters import rest_framework as filters
from .models import Job


class JobFilter(filters.FilterSet):
    """
    Filter class for Job model
    """
    title = filters.CharFilter(lookup_expr='icontains')
    job_type = filters.MultipleChoiceFilter(choices=Job.JOB_TYPE_CHOICES)
    experience_level = filters.MultipleChoiceFilter(choices=Job.EXPERIENCE_LEVEL_CHOICES)
    location = filters.CharFilter(field_name='location', lookup_expr='icontains')
    city = filters.CharFilter(lookup_expr='icontains')
    country = filters.CharFilter(lookup_expr='icontains')
    is_remote = filters.BooleanFilter()
    is_active = filters.BooleanFilter()
    salary_min_gte = filters.NumberFilter(field_name='salary_min', lookup_expr='gte')
    salary_max_lte = filters.NumberFilter(field_name='salary_max', lookup_expr='lte')
    posted_after = filters.DateFilter(field_name='posted_date', lookup_expr='gte')
    posted_before = filters.DateFilter(field_name='posted_date', lookup_expr='lte')
    employer = filters.NumberFilter(field_name='employer__id')
    
    class Meta:
        model = Job
        fields = [
            'title', 'job_type', 'experience_level', 'location', 'city',
            'country', 'is_remote', 'is_active', 'employer'
        ]
