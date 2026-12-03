from django.http import HttpResponse
from django.shortcuts import render

from .models import Specialty


def home(request, name='3A27'):
    return HttpResponse(f"hello {name}!!", content_type='text/plain; charset=utf-8')


def list_specialties(request):
    specialties = Specialty.objects.order_by('name')
    return render(request, 'account/specialties.html', {'specialties': specialties})
