from django.db.models import Q
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from ..models import Event
from ..serializers import EventSerializer
from ..permissions import IsOrganizerOrReadOnly, IsInvitedOrPublic
from ..pagination import EventPagination
from ..filters import EventFilter
from ..tasks import send_event_created_email


class EventViewSet(viewsets.ModelViewSet):
    """
    Event API:
    - POST /events/          (create; authenticated)
    - GET /events/           (list public + allowed private)
    - GET /events/{id}/      (detail)
    - PUT/PATCH /events/{id}/ (update; only organizer)
    - DELETE /events/{id}/   (delete; only organizer)
    """
    queryset = Event.objects.all().select_related('organizer')
    serializer_class = EventSerializer
    pagination_class = EventPagination

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = EventFilter
    search_fields = ['title', 'description', 'location', 'organizer__username']
    ordering_fields = ['start_time', 'created_at']

    def get_permissions(self):
        if self.action == 'list':
            # Listing uses queryset filtering for visibility; anyone can list
            return [AllowAny()]
        elif self.action == 'retrieve':
            # Detail view must respect private/public access
            return [IsInvitedOrPublic()]
        elif self.action == 'create':
            return [IsAuthenticated()]
        else:
            # update/delete
            return [IsAuthenticated(), IsOrganizerOrReadOnly()]

    def get_queryset(self):
        """
        List:
          - Anonymous: only public events
          - Authenticated: public events + events they organized or are invited to
        """
        qs = super().get_queryset()
        user = self.request.user

        if self.action == 'list':
            if user.is_authenticated:
                return qs.filter(
                    Q(is_public=True) |
                    Q(organizer=user) |
                    Q(invited_users=user)
                ).distinct()
            else:
                return qs.filter(is_public=True)

        return qs

    def perform_create(self, serializer):
        event = serializer.save(organizer=self.request.user)
        # Bonus: async email via Celery
        if self.request.user.email:
            try:
                send_event_created_email.delay(event.id, self.request.user.email)
            except Exception:
                # Ignore errors if Celery/broker not running (for assignment)
                pass
