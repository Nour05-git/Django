from django.contrib import admin
from .models import Appointment, Status


class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0
    fields = ("doctor", "appointement_date", "duration_minute", "Status", "reason")


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("appointement_date", "doctor", "patient", "duration_minute", "Status")
    list_filter = ("Status", "doctor")
    ordering = ("-appointement_date",)

    # Question 4.6
    readonly_fields = ("createdAt", "updatedAt")

    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointement_date", "duration_minute", "Status")}),
        ("Dossier", {"fields": ("reason",)}),
        ("Suivi", {"fields": ("createdAt", "updatedAt")}),
    )

    # Question 4.8
    actions = ["confirmer_rendez_vous", "annuler_rendez_vous"]

    @admin.action(description="Confirmer les rendez-vous sélectionnés")
    def confirmer_rendez_vous(self, request, queryset):
        nb = queryset.update(Status=Status.CONFIRMED)
        self.message_user(request, f"{nb} rendez-vous confirmé(s).")

    @admin.action(description="Annuler les rendez-vous sélectionnés")
    def annuler_rendez_vous(self, request, queryset):
        nb = queryset.update(Status=Status.CANCELLED)
        self.message_user(request, f"{nb} rendez-vous annulé(s).")