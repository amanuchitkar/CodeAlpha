from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Employer


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model"""
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']
        read_only_fields = ['id']


class EmployerSerializer(serializers.ModelSerializer):
    """Serializer for Employer model"""
    user = UserSerializer(read_only=True)
    total_jobs_posted = serializers.ReadOnlyField()
    active_jobs = serializers.ReadOnlyField()
    
    class Meta:
        model = Employer
        fields = [
            'id', 'user', 'company_name', 'description', 'industry', 
            'website', 'company_size', 'contact_email', 'contact_phone',
            'address', 'city', 'state', 'country', 'postal_code',
            'logo', 'verified', 'created_at', 'updated_at',
            'total_jobs_posted', 'active_jobs'
        ]
        read_only_fields = ['id', 'verified', 'created_at', 'updated_at']


class EmployerCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating employer profile"""
    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, style={'input_type': 'password'})
    email = serializers.EmailField(write_only=True)
    first_name = serializers.CharField(write_only=True, required=False)
    last_name = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Employer
        fields = [
            'username', 'password', 'email', 'first_name', 'last_name',
            'company_name', 'description', 'industry', 'website', 
            'company_size', 'contact_email', 'contact_phone',
            'address', 'city', 'state', 'country', 'postal_code', 'logo'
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
        
        # Create employer profile
        employer = Employer.objects.create(user=user, **validated_data)
        return employer
