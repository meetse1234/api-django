Event Management System API
A RESTful backend built using Django and Django REST Framework (DRF) that allows users to create events, RSVP, and leave reviews.
The system includes authentication using JWT, custom permissions, pagination, filtering, and optional background tasks using Celery.
Features
User authentication using JWT
Create, update, delete events (organizer only)
Public & private events
RSVP to events (Going / Maybe / Not Going)
Event reviews with ratings
Pagination for event & review lists
Search + filtering (title, location, organizer)
Tech Stack
Python 3
Django 5
Django REST Framework
SimpleJWT Authentication
SQLite (default)

1. Install Django and Django REST Framework
   pip install -r requirements.txt

2. Run migrations
   python manage.py makemigrations
   python manage.py migrate

3. Create admin user
   python manage.py createsuperuser

4. Start the development server
   python manage.py runserver
