from django_filters import rest_framework as filters
from .models import Event


class EventFilter(filters.FilterSet):
    """
    Allows filtering events by title, location, organizer, and is_public.
    """

    title = filters.CharFilter(field_name='title', lookup_expr='icontains')
    location = filters.CharFilter(field_name='location', lookup_expr='icontains')
    organizer = filters.CharFilter(field_name='organizer__username', lookup_expr='icontains')

    class Meta:
        model = Event
        fields = ['title', 'location', 'organizer', 'is_public']
