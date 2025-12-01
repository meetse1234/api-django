from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from django.utils import timezone
from datetime import timedelta

from .models import Event


class EventAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='pass1234')
        self.client.login(username='testuser', password='pass1234')

    def test_create_event(self):
        url = reverse('event-list')  # from router
        data = {
            "title": "Test Event",
            "description": "Test description",
            "location": "Online",
            "start_time": (timezone.now() + timedelta(hours=1)).isoformat(),
            "end_time": (timezone.now() + timedelta(hours=2)).isoformat(),
            "is_public": True
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Event.objects.count(), 1)
        self.assertEqual(Event.objects.first().organizer, self.user)
