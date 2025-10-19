from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from .models import Candidate
from .serializers import CandidateSerializer, CandidateCreateSerializer, CandidateListSerializer


class IsCandidateOwner(permissions.BasePermission):
    """
    Custom permission to only allow candidates to edit their own profile
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        # Write permissions only to the owner
        return obj.user == request.user


class CandidateViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing candidate profiles
    
    list: Get all candidate profiles
    create: Create a new candidate profile
    retrieve: Get a specific candidate profile
    update: Update a candidate profile
    partial_update: Partially update a candidate profile
    destroy: Delete a candidate profile
    """
    queryset = Candidate.objects.all()
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, IsCandidateOwner]
    parser_classes = [MultiPartParser, FormParser]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return CandidateCreateSerializer
        elif self.action == 'list':
            return CandidateListSerializer
        return CandidateSerializer
    
    def create(self, request, *args, **kwargs):
        """Create a new candidate profile with user account"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        candidate = serializer.save()
        
        # Return the created candidate with full details
        output_serializer = CandidateSerializer(candidate)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        """Get the current user's candidate profile"""
        try:
            candidate = Candidate.objects.get(user=request.user)
            serializer = self.get_serializer(candidate)
            return Response(serializer.data)
        except Candidate.DoesNotExist:
            return Response(
                {'detail': 'No candidate profile found for this user.'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    @action(detail=True, methods=['post', 'put'], parser_classes=[MultiPartParser, FormParser])
    def upload_resume(self, request, pk=None):
        """Upload or update resume"""
        candidate = self.get_object()
        
        # Check permission
        if candidate.user != request.user:
            return Response(
                {'detail': 'You do not have permission to modify this profile.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        if 'resume' not in request.FILES:
            return Response(
                {'detail': 'No resume file provided.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        candidate.resume = request.FILES['resume']
        candidate.save()
        
        serializer = self.get_serializer(candidate)
        return Response(serializer.data)
    
    @action(detail=True, methods=['delete'])
    def delete_resume(self, request, pk=None):
        """Delete resume"""
        candidate = self.get_object()
        
        # Check permission
        if candidate.user != request.user:
            return Response(
                {'detail': 'You do not have permission to modify this profile.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        if candidate.resume:
            candidate.resume.delete()
            candidate.save()
            return Response({'detail': 'Resume deleted successfully.'})
        else:
            return Response(
                {'detail': 'No resume to delete.'},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=True, methods=['get'])
    def applications(self, request, pk=None):
        """Get all applications submitted by this candidate"""
        candidate = self.get_object()
        
        # Only the candidate themselves can see their applications
        if candidate.user != request.user:
            return Response(
                {'detail': 'You do not have permission to view these applications.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        applications = candidate.applications.all()
        from applications.serializers import ApplicationSerializer
        serializer = ApplicationSerializer(applications, many=True)
        return Response(serializer.data)
