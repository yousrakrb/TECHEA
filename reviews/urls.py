from django.urls import path
from . import views

urlpatterns = [
    path('', views.review_list, name='review-list'),
    path('create/', views.create_review, name='review-create'),
]
