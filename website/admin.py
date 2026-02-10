"""
Admin configuration for website app.
"""
from django.contrib import admin
from .models import ContactSubmission


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    """Admin interface for contact submissions."""
    list_display = ('name', 'email', 'company', 'submitted_at')
    list_filter = ('submitted_at',)
    search_fields = ('name', 'email', 'company', 'message')
    readonly_fields = ('submitted_at',)
    
    def has_add_permission(self, request):
        # Disable adding submissions from admin
        return False
