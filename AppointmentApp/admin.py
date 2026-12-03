from datetime import timedelta
from django.utils import timezone
from django.contrib import admin
from AppointmentApp.models import Appointment


@admin.action(description='Confirmer les rendez-vous sélectionnés')
def confirm_appointment(modeladmin, request, queryset):
    queryset.update(status='CONFIRMED')


class DateAppointmentFilter(admin.SimpleListFilter):

    title = 'Date du rendez-vous'
    parameter_name = 'date_filter'

    def lookups(self, request, model_admin):
        return (
            ('today', 'Today'),
            ('upcoming', 'Upcoming app'),
            ('week', 'This week'),
        )

    def queryset(self, request, queryset):

        today = timezone.localdate()

        if self.value() == 'today':
            return queryset.filter(
                appointment_date__date=today
            )

        elif self.value() == 'upcoming':
            return queryset.filter(
                appointment_date__gt=timezone.now()
            )

        elif self.value() == 'week':
            start = today - timedelta(days=today.weekday())
            end = start + timedelta(days=6)

            return queryset.filter(
                appointment_date__date__range=(start, end)
            )

        return queryset


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):

    actions = [confirm_appointment]

    list_display = (
        'reason', 'status', 'appointment_date',
        'doctor', 'patient'
    )

    list_filter = (
        'status', 'appointment_date', DateAppointmentFilter
    )

    list_editable = ('status',)

    search_fields = ('reason', 'status')

    ordering = ('-appointment_date',)

    fieldsets = (
        ('Description', {
            'fields': ('reason', 'prescription', 'status')
        }),
        ('Details', {
            'fields': ('appointment_date', 'doctor', 'patient')
        }),
        ('Dates', {
            'fields': ('created_at', 'updated_at')
        }),
    )

    readonly_fields = ('created_at', 'updated_at')