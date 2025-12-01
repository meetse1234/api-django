from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from ..models import Event, RSVP
from ..serializers import RSVPSerializer
from ..permissions import IsInvitedOrPublic


class RSVPCreateView(generics.CreateAPIView):
    """
    POST /events/{event_id}/rsvp/
    Authenticated users can RSVP to an event.
    """
    serializer_class = RSVPSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        event_id = self.kwargs['event_id']
        event = get_object_or_404(Event, pk=event_id)

        # Check access for private events
        perm = IsInvitedOrPublic()
        if not perm.has_object_permission(self.request, self, event):
            raise PermissionDenied("You do not have access to this event.")

        serializer.save(event=event, user=self.request.user)


class RSVPUpdateView(generics.UpdateAPIView):
    """
    PATCH /events/{event_id}/rsvp/{user_id}/
    Either that user or the event organizer can update RSVP.
    """
    serializer_class = RSVPSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        event_id = self.kwargs['event_id']
        user_id = self.kwargs['user_id']

        event = get_object_or_404(Event, pk=event_id)
        rsvp = get_object_or_404(RSVP, event=event, user__id=user_id)

        # Only RSVP owner or organizer can update
        if self.request.user != rsvp.user and self.request.user != event.organizer:
            raise PermissionDenied("You cannot update this RSVP.")

        return rsvp
