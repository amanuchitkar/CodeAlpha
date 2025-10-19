from rest_framework import viewsets, status, permissions, serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Q
from .models import Application
from .serializers import (
    ApplicationSerializer, 
    ApplicationCreateSerializer, 
    ApplicationUpdateSerializer,
    ApplicationListSerializer
)


class IsApplicationOwnerOrEmployer(permissions.BasePermission):
    """
    Custom permission to allow candidates to view/edit their applications
    and employers to view/update applications for their jobs
    """
    
    def has_object_permission(self, request, view, obj):
        # Candidate can view their own applications
        if hasattr(request.user, 'candidate_profile') and obj.candidate == request.user.candidate_profile:
            # Candidates can only withdraw their applications
            if request.method == 'DELETE':
                return True
            # Candidates can view but not update
            return request.method in permissions.SAFE_METHODS
        
        # Employer can view and update applications for their jobs
        if hasattr(request.user, 'employer_profile') and obj.job.employer == request.user.employer_profile:
            return True
        
        return False


class ApplicationViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing job applications
    
    list: Get all applications (filtered by user role)
    create: Submit a new job application
    retrieve: Get a specific application
    update: Update application status (employer only)
    partial_update: Partially update application
    destroy: Withdraw application (candidate only)
    """
    queryset = Application.objects.all()
    permission_classes = [permissions.IsAuthenticated, IsApplicationOwnerOrEmployer]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return ApplicationCreateSerializer
        elif self.action in ['update', 'partial_update']:
            return ApplicationUpdateSerializer
        elif self.action == 'list':
            return ApplicationListSerializer
        return ApplicationSerializer
    
    def get_queryset(self):
        queryset = Application.objects.select_related(
            'job', 'job__employer', 'candidate', 'candidate__user'
        )
        
        user = self.request.user
        
        # Filter based on user role
        if hasattr(user, 'candidate_profile'):
            # Candidates see only their applications
            queryset = queryset.filter(candidate=user.candidate_profile)
        elif hasattr(user, 'employer_profile'):
            # Employers see applications for their jobs
            queryset = queryset.filter(job__employer=user.employer_profile)
        else:
            # No profile - empty queryset
            queryset = queryset.none()
        
        return queryset
    
    def perform_create(self, serializer):
        """Create application with current candidate"""
        if not hasattr(self.request.user, 'candidate_profile'):
            raise serializers.ValidationError("User must have a candidate profile to apply for jobs")
        
        serializer.save(candidate=self.request.user.candidate_profile)
    
    def perform_update(self, serializer):
        """Only employers can update applications"""
        if not hasattr(self.request.user, 'employer_profile'):
            raise serializers.ValidationError("Only employers can update application status")
        
        serializer.save()
    
    def destroy(self, request, *args, **kwargs):
        """Candidates can withdraw their applications"""
        application = self.get_object()
        
        # Check if user is the candidate
        if not hasattr(request.user, 'candidate_profile') or application.candidate != request.user.candidate_profile:
            return Response(
                {'detail': 'You can only withdraw your own applications.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Update status to WITHDRAWN instead of deleting
        application.status = 'WITHDRAWN'
        application.save()
        
        return Response({'detail': 'Application withdrawn successfully.'}, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def my_applications(self, request):
        """Get applications for current user (candidate or employer)"""
        queryset = self.get_queryset()
        
        # Apply filters
        status_filter = request.query_params.get('status', None)
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Paginate
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = ApplicationSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = ApplicationSerializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get application statistics"""
        queryset = self.get_queryset()
        
        # Overall stats
        total = queryset.count()
        
        # Status breakdown
        status_counts = queryset.values('status').annotate(count=Count('id'))
        status_breakdown = {item['status']: item['count'] for item in status_counts}
        
        stats = {
            'total_applications': total,
            'status_breakdown': status_breakdown,
        }
        
        # Additional stats for employers
        if hasattr(request.user, 'employer_profile'):
            stats['jobs_with_applications'] = queryset.values('job').distinct().count()
            stats['pending_review'] = queryset.filter(status='PENDING').count()
        
        # Additional stats for candidates
        if hasattr(request.user, 'candidate_profile'):
            stats['active_applications'] = queryset.filter(
                status__in=['PENDING', 'REVIEWED', 'SHORTLISTED', 'INTERVIEW']
            ).count()
        
        return Response(stats)
    
    @action(detail=True, methods=['post'])
    def shortlist(self, request, pk=None):
        """Shortlist an application (employer only)"""
        application = self.get_object()
        
        if not hasattr(request.user, 'employer_profile') or application.job.employer != request.user.employer_profile:
            return Response(
                {'detail': 'Only the employer can shortlist applications.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        application.status = 'SHORTLISTED'
        application.save()
        
        serializer = self.get_serializer(application)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """Reject an application (employer only)"""
        application = self.get_object()
        
        if not hasattr(request.user, 'employer_profile') or application.job.employer != request.user.employer_profile:
            return Response(
                {'detail': 'Only the employer can reject applications.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        application.status = 'REJECTED'
        application.save()
        
        serializer = self.get_serializer(application)
        return Response(serializer.data)
