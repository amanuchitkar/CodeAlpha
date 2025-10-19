from rest_framework import serializers
from .models import Job
from employers.serializers import EmployerSerializer
from employers.models import Employer


class JobSerializer(serializers.ModelSerializer):
    """Serializer for Job model"""
    employer = EmployerSerializer(read_only=True)
    employer_id = serializers.PrimaryKeyRelatedField(
        queryset=Employer.objects.all(), source='employer', write_only=True, required=False
    )
    applications_count = serializers.ReadOnlyField()
    is_expired = serializers.ReadOnlyField()
    
    class Meta:
        model = Job
        fields = [
            'id', 'employer', 'employer_id', 'title', 'description',
            'requirements', 'responsibilities', 'job_type', 'experience_level',
            'salary_min', 'salary_max', 'salary_currency', 'salary_period',
            'location', 'city', 'state', 'country', 'is_remote',
            'skills_required', 'benefits', 'is_active', 'posted_date',
            'application_deadline', 'updated_at', 'vacancies',
            'applications_count', 'is_expired'
        ]
        read_only_fields = ['id', 'posted_date', 'updated_at']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            # Set the queryset for employer_id based on current user
            if hasattr(request.user, 'employer_profile'):
                from employers.models import Employer
                self.fields['employer_id'].queryset = Employer.objects.filter(
                    user=request.user
                )
            else:
                from employers.models import Employer
                self.fields['employer_id'].queryset = Employer.objects.all()


class JobCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer for creating and updating jobs"""
    
    class Meta:
        model = Job
        fields = [
            'title', 'description', 'requirements', 'responsibilities',
            'job_type', 'experience_level', 'salary_min', 'salary_max',
            'salary_currency', 'salary_period', 'location', 'city', 'state',
            'country', 'is_remote', 'skills_required', 'benefits',
            'is_active', 'application_deadline', 'vacancies'
        ]


class JobListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for job listings"""
    employer_name = serializers.CharField(source='employer.company_name', read_only=True)
    applications_count = serializers.ReadOnlyField()
    
    class Meta:
        model = Job
        fields = [
            'id', 'title', 'employer_name', 'job_type', 'experience_level',
            'location', 'city', 'is_remote', 'salary_min', 'salary_max',
            'salary_currency', 'posted_date', 'application_deadline',
            'applications_count', 'is_active'
        ]
