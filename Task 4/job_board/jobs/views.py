from rest_framework import viewsets, status, permissions, filters, serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import Job
from .serializers import JobSerializer, JobCreateUpdateSerializer, JobListSerializer
from .filters import JobFilter
from .permissions import IsEmployerOrReadOnly


class JobViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing job listings
    
    list: Get all job listings with filtering options
    create: Create a new job listing
    retrieve: Get a specific job listing
    update: Update a job listing
    partial_update: Partially update a job listing
    destroy: Delete a job listing
    """
    queryset = Job.objects.all()
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsEmployerOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = JobFilter
    search_fields = ['title', 'description', 'skills_required', 'employer__company_name']
    ordering_fields = ['posted_date', 'application_deadline', 'salary_min', 'salary_max']
    ordering = ['-posted_date']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return JobListSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return JobCreateUpdateSerializer
        return JobSerializer
    
    def get_queryset(self):
        queryset = Job.objects.select_related('employer', 'employer__user')
        
        # Filter by active status if requested
        if self.action == 'list':
            active_only = self.request.query_params.get('active_only', 'false')
            if active_only.lower() == 'true':
                queryset = queryset.filter(is_active=True)
        
        return queryset
    
    def perform_create(self, serializer):
        """Associate job with the employer's profile"""
        if hasattr(self.request.user, 'employer_profile'):
            serializer.save(employer=self.request.user.employer_profile)
        else:
            raise serializers.ValidationError("User must have an employer profile to create jobs")
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """
        Advanced search endpoint with multiple filters
        Query params: q, job_type, experience_level, location, is_remote, min_salary, max_salary
        """
        queryset = self.get_queryset()
        
        # Text search
        q = request.query_params.get('q', None)
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) |
                Q(description__icontains=q) |
                Q(skills_required__icontains=q) |
                Q(employer__company_name__icontains=q)
            )
        
        # Filter by job type
        job_type = request.query_params.get('job_type', None)
        if job_type:
            queryset = queryset.filter(job_type=job_type)
        
        # Filter by experience level
        experience_level = request.query_params.get('experience_level', None)
        if experience_level:
            queryset = queryset.filter(experience_level=experience_level)
        
        # Filter by location
        location = request.query_params.get('location', None)
        if location:
            queryset = queryset.filter(
                Q(city__icontains=location) |
                Q(state__icontains=location) |
                Q(country__icontains=location)
            )
        
        # Filter by remote
        is_remote = request.query_params.get('is_remote', None)
        if is_remote is not None:
            queryset = queryset.filter(is_remote=is_remote.lower() == 'true')
        
        # Filter by salary range
        min_salary = request.query_params.get('min_salary', None)
        if min_salary:
            queryset = queryset.filter(salary_max__gte=min_salary)
        
        max_salary = request.query_params.get('max_salary', None)
        if max_salary:
            queryset = queryset.filter(salary_min__lte=max_salary)
        
        # Only active jobs
        queryset = queryset.filter(is_active=True)
        
        # Paginate results
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = JobListSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = JobListSerializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def applications(self, request, pk=None):
        """Get all applications for this job"""
        job = self.get_object()
        
        # Only employer who posted the job can see applications
        if not hasattr(request.user, 'employer_profile') or job.employer != request.user.employer_profile:
            return Response(
                {'detail': 'You do not have permission to view these applications.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        applications = job.applications.all()
        from applications.serializers import ApplicationSerializer
        serializer = ApplicationSerializer(applications, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def toggle_active(self, request, pk=None):
        """Toggle job active status"""
        job = self.get_object()
        
        # Only employer who posted the job can toggle
        if not hasattr(request.user, 'employer_profile') or job.employer != request.user.employer_profile:
            return Response(
                {'detail': 'You do not have permission to modify this job.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        job.is_active = not job.is_active
        job.save()
        
        serializer = self.get_serializer(job)
        return Response(serializer.data)
