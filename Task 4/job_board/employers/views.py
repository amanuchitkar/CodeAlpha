from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Employer
from .serializers import EmployerSerializer, EmployerCreateSerializer


class IsEmployerOwner(permissions.BasePermission):
    """
    Custom permission to only allow employers to edit their own profile
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write permissions only to the owner
        return obj.user == request.user


class EmployerViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing employer profiles
    
    list: Get all employer profiles
    create: Create a new employer profile
    retrieve: Get a specific employer profile
    update: Update an employer profile
    partial_update: Partially update an employer profile
    destroy: Delete an employer profile
    """
    queryset = Employer.objects.all()
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsEmployerOwner]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return EmployerCreateSerializer
        return EmployerSerializer
    
    def create(self, request, *args, **kwargs):
        """Create a new employer profile with user account"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        employer = serializer.save()
        
        # Return the created employer with full details
        output_serializer = EmployerSerializer(employer)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        """Get the current user's employer profile"""
        try:
            employer = Employer.objects.get(user=request.user)
            serializer = self.get_serializer(employer)
            return Response(serializer.data)
        except Employer.DoesNotExist:
            return Response(
                {'detail': 'No employer profile found for this user.'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['get'])
    def jobs(self, request, pk=None):
        """Get all jobs posted by this employer"""
        employer = self.get_object()
        jobs = employer.job_listings.all()
        
        from jobs.serializers import JobSerializer
        serializer = JobSerializer(jobs, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def statistics(self, request, pk=None):
        """Get statistics for this employer"""
        employer = self.get_object()
        
        stats = {
            'total_jobs_posted': employer.total_jobs_posted,
            'active_jobs': employer.active_jobs,
            'total_applications': sum(job.applications.count() for job in employer.job_listings.all()),
            'company_name': employer.company_name,
            'member_since': employer.created_at,
        }
        
        return Response(stats)
