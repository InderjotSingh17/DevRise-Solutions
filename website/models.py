"""
Models for website app - Compatible with your existing form
"""
from django.db import models


class ContactSubmission(models.Model):
    """Model for contact form submissions."""
    
    # Service choices matching your HTML form
    SERVICE_CHOICES = [
        ('talent_staffing', 'Talent Staffing & Workforce Solutions'),
        ('consulting', 'Consulting Services'),
        ('devrise_university', 'DevRise University'),
        ('other', 'Other'),
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    company = models.CharField(max_length=150, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES, blank=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Contact Submission'
        verbose_name_plural = 'Contact Submissions'
        db_table = 'website_contactsubmission'  # Explicit table name
    
    def __str__(self):
        return f"{self.name} - {self.email}"
    
    def get_service_display(self):
        """Get human-readable service name."""
        service_dict = dict(self.SERVICE_CHOICES)
        return service_dict.get(self.service, '')