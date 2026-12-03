from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='homepage'),
    path('path', views.home),
    path('specialties/', views.list_specialties, name='specialties'),
    path('specialties/<int:pk>/', views.specialty_detail, name='specialty_detail'),
    path('<str:name>/', views.home, name='greeting'),
]
