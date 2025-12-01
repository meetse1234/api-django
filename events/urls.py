from django.urls import path, include
from rest_framework.routers import DefaultRouter

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views.event_views import EventViewSet
from .views.rsvp_views import RSVPCreateView, RSVPUpdateView
from .views.review_views import ReviewListCreateView

router = DefaultRouter()
router.register(r'events', EventViewSet, basename='event')

urlpatterns = [
    # JWT Auth
    path('auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Events CRUD
    path('', include(router.urls)),

    # RSVP endpoints
    path('events/<int:event_id>/rsvp/', RSVPCreateView.as_view(), name='event-rsvp-create'),
    path('events/<int:event_id>/rsvp/<int:user_id>/', RSVPUpdateView.as_view(), name='event-rsvp-update'),

    # Review endpoints
    path('events/<int:event_id>/reviews/', ReviewListCreateView.as_view(), name='event-reviews'),
]
