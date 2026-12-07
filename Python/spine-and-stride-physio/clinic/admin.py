from django.contrib import admin
from .models import TreatmentType, Service, Booking

@admin.register(TreatmentType)
class TreatmentTypeAdmin(admin.ModelAdmin):
    list_display = ("type_no", "name", "max_sessions", "rate_description")
    search_fields = ("name",)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "treatment_type")
    search_fields = ("code", "name")
    list_filter = ("treatment_type",)

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "phone", "service", "date", "quantity", "amount", "status", "created")
    search_fields = ("name", "phone", "service__name")
    list_filter = ("status", "service__treatment_type")
