from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from ..models import Event, Review
from ..serializers import ReviewSerializer
from ..permissions import IsInvitedOrPublic
from ..pagination import ReviewPagination


class ReviewListCreateView(generics.ListCreateAPIView):
    """
    GET  /events/{event_id}/reviews/   -> list reviews for event
    POST /events/{event_id}/reviews/   -> add review (authenticated)
    """
    serializer_class = ReviewSerializer
    pagination_class = ReviewPagination

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticatedOrReadOnly()]
        return [IsAuthenticated()]

    def get_queryset(self):
        event_id = self.kwargs['event_id']
        event = get_object_or_404(Event, pk=event_id)

        # Check access to event
        perm = IsInvitedOrPublic()
        if not perm.has_object_permission(self.request, self, event):
            raise PermissionDenied("You do not have access to this event.")

        return Review.objects.filter(event=event).select_related('user')

    def perform_create(self, serializer):
        event_id = self.kwargs['event_id']
        event = get_object_or_404(Event, pk=event_id)

        perm = IsInvitedOrPublic()
        if not perm.has_object_permission(self.request, self, event):
            raise PermissionDenied("You do not have access to this event.")

        serializer.save(event=event, user=self.request.user)
