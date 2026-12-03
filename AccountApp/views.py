from django.contrib.auth.mixins import PermissionRequiredMixin
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Specialty


def home(request, name='3A27'):
    return HttpResponse(f"hello {name}!!", content_type='text/plain; charset=utf-8')


class ListSpecialtiesView(ListView):
    model = Specialty
    template_name = 'account/specialties.html'
    context_object_name = 'specialties'
    ordering = 'name'


class AddSpecialtyView(PermissionRequiredMixin, CreateView):
    permission_required = 'AccountApp.add_specialty'
    login_url = reverse_lazy('admin:login')
    model = Specialty
    fields = ('name',)
    template_name = 'account/specialty_form.html'
    success_url = reverse_lazy('specialties')


def specialty_detail(request, pk):
    specialty = get_object_or_404(Specialty, pk=pk)
    return render(request, 'account/specialty_detail.html', {'specialty': specialty})
