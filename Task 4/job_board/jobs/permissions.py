from rest_framework import permissions


class IsEmployerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow employers to create/edit jobs
    """
    
    def has_permission(self, request, view):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions only to authenticated users with employer profile
        return request.user and request.user.is_authenticated and hasattr(request.user, 'employer_profile')
    
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Write permissions only to the employer who posted the job
        return hasattr(request.user, 'employer_profile') and obj.employer == request.user.employer_profile
