from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsOrganizerOrReadOnly(BasePermission):
    """
    Only the organizer of an event can update or delete it.
    Others have read-only access.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions: allow GET, HEAD, OPTIONS
        if request.method in SAFE_METHODS:
            return True
        # Write permissions: only organizer
        return obj.organizer == request.user


class IsInvitedOrPublic(BasePermission):
    """
    Private events (is_public=False) are visible only to:
    - organizer
    - invited users
    Public events are visible to everyone.
    """

    def has_object_permission(self, request, view, obj):
        if obj.is_public:
            return True
        if not request.user.is_authenticated:
            return False
        return obj.organizer == request.user or request.user in obj.invited_users.all()
