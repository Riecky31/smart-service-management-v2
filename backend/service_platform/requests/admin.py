from django.contrib import admin
from .models import ServiceRequest, WorkAssignment

@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ('customer', 'description', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__name', 'category')
    
@admin.register(WorkAssignment)
class WorkAssignmentAdmin(admin.ModelAdmin):
    list_display = ('service_request', 'technician', 'assigned_at')
    search_fields = ('service_request__category', 'technician__name')