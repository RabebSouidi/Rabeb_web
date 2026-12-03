from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='homepage'),
    path('path', views.home),
    path('specialties/', views.ListSpecialtiesView.as_view(), name='specialties'),
    path('specialties/add/', views.AddSpecialtyView.as_view(), name='specialty_add'),
    path('specialties/<int:pk>/', views.specialty_detail, name='specialty_detail'),
    path('<str:name>/', views.home, name='greeting'),
]
