from django.contrib import admin

from AccountApp.models import *

# Register your models here.
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    pass

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    pass

@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    pass