from django.urls import path
from . import views

urlpatterns = [
    path('', views.profile_list, name='profile-list'),
    path('create/', views.create_profile, name='profile-create'),
]
