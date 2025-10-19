from rest_framework import serializers
from .models import Application
from jobs.serializers import JobListSerializer
from candidates.serializers import CandidateListSerializer
from jobs.models import Job
from candidates.models import Candidate


class ApplicationSerializer(serializers.ModelSerializer):
    """Serializer for Application model"""
    job = JobListSerializer(read_only=True)
    job_id = serializers.PrimaryKeyRelatedField(
        queryset=Job.objects.all(), source='job', write_only=True, required=False
    )
    candidate = CandidateListSerializer(read_only=True)
    candidate_id = serializers.PrimaryKeyRelatedField(
        queryset=Candidate.objects.all(), source='candidate', write_only=True, required=False
    )
    employer_name = serializers.CharField(source='job.employer.company_name', read_only=True)
    
    class Meta:
        model = Application
        fields = [
            'id', 'job', 'job_id', 'candidate', 'candidate_id',
            'employer_name', 'cover_letter', 'expected_salary',
            'available_from', 'status', 'employer_notes',
            'applied_at', 'updated_at', 'reviewed_at'
        ]
        read_only_fields = ['id', 'applied_at', 'updated_at', 'reviewed_at']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        request = self.context.get('request')
        
        if request and hasattr(request, 'user'):
            from jobs.models import Job
            from candidates.models import Candidate
            
            # Set querysets
            self.fields['job_id'].queryset = Job.objects.filter(is_active=True)
            
            if hasattr(request.user, 'candidate_profile'):
                self.fields['candidate_id'].queryset = Candidate.objects.filter(
                    user=request.user
                )
            else:
                self.fields['candidate_id'].queryset = Candidate.objects.all()


class ApplicationCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating applications"""
    
    class Meta:
        model = Application
        fields = [
            'job', 'cover_letter', 'expected_salary', 'available_from'
        ]
    
    def validate_job(self, value):
        """Validate that the job is active"""
        if not value.is_active:
            raise serializers.ValidationError("This job is no longer accepting applications.")
        
        # Check if application already exists
        request = self.context.get('request')
        if request and hasattr(request.user, 'candidate_profile'):
            candidate = request.user.candidate_profile
            if Application.objects.filter(job=value, candidate=candidate).exists():
                raise serializers.ValidationError("You have already applied for this job.")
        
        return value


class ApplicationUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating application status (employer only)"""
    
    class Meta:
        model = Application
        fields = ['status', 'employer_notes']


class ApplicationListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for application listings"""
    job_title = serializers.CharField(source='job.title', read_only=True)
    candidate_name = serializers.CharField(source='candidate.full_name', read_only=True)
    employer_name = serializers.CharField(source='job.employer.company_name', read_only=True)
    
    class Meta:
        model = Application
        fields = [
            'id', 'job_title', 'candidate_name', 'employer_name',
            'status', 'applied_at', 'updated_at'
        ]
