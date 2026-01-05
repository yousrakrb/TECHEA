from django.urls import path
from . import views

urlpatterns = [
    path('', views.paper_list, name='paper-list'),
    path('create/', views.create_paper, name='paper-create'),
]
