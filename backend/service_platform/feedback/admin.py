from django.contrib import admin
from .models import Feedback

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('service_request', 'rating', 'comments')
    search_fields = ('service_request__category', 'comments')
