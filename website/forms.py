"""
Forms for website app - Simplified and working version
"""
from django import forms
from .models import ContactSubmission


class ContactForm(forms.ModelForm):
    """Form for contact submissions."""
    
    class Meta:
        model = ContactSubmission
        fields = ['name', 'email', 'company', 'phone', 'service', 'message']
        
    def clean_email(self):
        """Validate email format."""
        email = self.cleaned_data.get('email')
        if email:
            email = email.lower().strip()
        return email
    
    def clean_name(self):
        """Validate name."""
        name = self.cleaned_data.get('name')
        if name:
            name = name.strip()
            if len(name) < 2:
                raise forms.ValidationError("Name must be at least 2 characters long.")
        return name
    
    def clean_message(self):
        """Validate message."""
        message = self.cleaned_data.get('message')
        if message:
            message = message.strip()
            if len(message) < 10:
                raise forms.ValidationError("Message must be at least 10 characters long.")
        return message