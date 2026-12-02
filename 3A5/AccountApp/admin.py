from django.contrib import admin

from AccountApp.models import *
from AppointmentApp.admin import AppointmentInline

# Register your models here.
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    #pass
    list_display = ('username', 'licence_number', 'phone')
    ordering = ('username',)
    search_fields = ('username',)
    list_filter = ('licence_number',)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'national_id',)
    ordering = ('username',)
    search_fields = ('username','national_id')
    list_filter = ('national_id',)
    inlines = [AppointmentInline]

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    ordering = ('name',)
    search_fields = ('name',)