from django.urls import path
from . import views

urlpatterns = [
    # EVENTS
    path('', views.event_list, name='event-list'),
    path('create/', views.create_event, name='event-create'),
    
    # SESSIONS
    path('sessions/', views.session_list, name='session-list'),
    path('sessions/create/', views.create_session, name='session-create'),
    
    # WORKSHOPS
    path('workshops/', views.workshop_list, name='workshop-list'),
    path('workshops/create/', views.create_workshop, name='workshop-create'),
]
