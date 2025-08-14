from rest_framework.permissions import BasePermission

class IsEditor(BasePermission):
    """
    Custom permission to only allow users in the 'Editor' group.
    """

    def has_permission(self, request, view):
        return request.user.groups.filter(name='Editor').exists()
