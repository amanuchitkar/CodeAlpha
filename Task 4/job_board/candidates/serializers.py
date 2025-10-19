from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Candidate


class CandidateUserSerializer(serializers.ModelSerializer):
    """Serializer for User model in candidate context"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class CandidateSerializer(serializers.ModelSerializer):
    """Serializer for Candidate model"""
    user = CandidateUserSerializer(read_only=True)
    applications_count = serializers.ReadOnlyField()
    has_resume = serializers.ReadOnlyField()
    
    class Meta:
        model = Candidate
        fields = [
            'id', 'user', 'full_name', 'phone', 'headline', 'summary',
            'skills', 'experience_years', 'education', 'resume',
            'portfolio_url', 'linkedin_url', 'github_url',
            'city', 'state', 'country', 'desired_job_type',
            'desired_salary_min', 'willing_to_relocate',
            'created_at', 'updated_at', 'applications_count', 'has_resume'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


class CandidateCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating candidate profile"""
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    email = serializers.EmailField(write_only=True)
    first_name = serializers.CharField(write_only=True, required=False)
    last_name = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Candidate
        fields = [
            'username', 'password', 'email', 'first_name', 'last_name',
            'full_name', 'phone', 'headline', 'summary', 'skills',
            'experience_years', 'education', 'resume', 'portfolio_url',
            'linkedin_url', 'github_url', 'city', 'state', 'country',
            'desired_job_type', 'desired_salary_min', 'willing_to_relocate'
        ]
    
    def create(self, validated_data):
        # Extract user data
        username = validated_data.pop('username')
        password = validated_data.pop('password')
        email = validated_data.pop('email')
        first_name = validated_data.pop('first_name', '')
        last_name = validated_data.pop('last_name', '')
        
        # Create user
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )
        
        # Create candidate profile
        candidate = Candidate.objects.create(user=user, **validated_data)
        return candidate


class CandidateListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for candidate listings"""
    
    class Meta:
        model = Candidate
        fields = [
            'id', 'full_name', 'headline', 'city', 'state', 'country',
            'experience_years', 'skills', 'has_resume'
        ]
