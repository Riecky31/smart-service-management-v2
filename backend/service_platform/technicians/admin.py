from django.contrib import admin
from .models import Technician

@admin.register(Technician)
class TechnicianAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone_number', 'availability')
    list_filter = ('availability', 'availability')
    search_fields = ('name', 'skillset')