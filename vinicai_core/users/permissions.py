# users/permissions.py
from rest_framework import permissions

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'admin'

class IsProductionManager(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'production'

class IsInventoryManager(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'inventory'

class IsAnalyticsManager(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'analytics'

class RoleBasedPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        # Get the required roles from the view
        required_roles = getattr(view, 'required_roles', [])
        
        # Allow admin access to everything
        if request.user.role == 'admin':
            return True
            
        return request.user.role in required_roles