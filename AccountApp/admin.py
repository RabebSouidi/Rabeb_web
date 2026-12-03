from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Doctor, Patient, Specialty
from AppointmentApp.models import Appointment


# Administration des utilisateurs
@admin.register(User)
class UserAdminPerso(UserAdmin):

    _information_fieldset = ('Information', {
        'fields': ('email', 'first_name', 'last_name')
    })

    # Remplace la section « Personal info » de Django à la modification.
    fieldsets = UserAdmin.fieldsets[:1] + (_information_fieldset,) + UserAdmin.fieldsets[2:]
    add_fieldsets = UserAdmin.add_fieldsets + (_information_fieldset,)


# Affichage des rendez-vous dans la fiche du médecin
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


# Administration des médecins
@admin.register(Doctor)
class DoctorPersoClass(UserAdminPerso):

    list_display = (
        'id', 'username', 'email', 'license_number',
        'phone', 'created_at', 'updated_at'
    )

    fieldsets = UserAdminPerso.fieldsets + (
        ('Doctor Information', {
            'fields': ('license_number', 'phone', 'specialties')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    add_fieldsets = UserAdminPerso.add_fieldsets + (
        ('Doctor Information', {
            'fields': ('license_number', 'phone', 'specialties')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')

    inlines = [AppointmentStacked]

    search_fields = ('username', 'email', 'license_number')

    list_filter = ('specialties', 'is_active')


# Administration des patients
@admin.register(Patient)
class PatientAdmin(UserAdminPerso):

    list_display = (
        'id', 'username', 'email', 'national_id',
        'phone', 'created_at', 'updated_at'
    )

    fieldsets = UserAdminPerso.fieldsets + (
        ('Patient Information', {
            'fields': ('national_id', 'phone', 'birth_date')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    add_fieldsets = UserAdminPerso.add_fieldsets + (
        ('Patient Information', {
            'fields': ('national_id', 'phone', 'birth_date')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')

    search_fields = ('username', 'email', 'national_id')


# Administration des spécialités
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):

    list_display = (
        'id', 'name', 'created_at', 'updated_at'
    )

    search_fields = ('name',)

    ordering = ('name',)

    readonly_fields = ('created_at', 'updated_at')
