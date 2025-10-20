from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_video, name='dashboard'),
    path('upload/', views.upload_video, name='upload_video'),
    path('enroll/', views.enroll_user, name='enroll_user'),
]
