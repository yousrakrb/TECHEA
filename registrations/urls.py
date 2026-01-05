from django.urls import path
from . import views

urlpatterns = [
    path('', views.registration_list, name='registration-list'),
    path('create/', views.create_registration, name='registration-create'),
]
