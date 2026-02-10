"""
Views for website app.
"""
from django.shortcuts import render
from django.contrib import messages
from .models import ContactSubmission


def home(request):
    """Render the home page."""
    return render(request, 'website/home.html')


def contact(request):
    """Handle contact form submissions."""
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        company = request.POST.get('company', '')
        message = request.POST.get('message', '')
        
        # Save to database
        ContactSubmission.objects.create(
            name=name,
            email=email,
            company=company,
            message=message
        )
        
        messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
        return render(request, 'website/home.html')
    
    return render(request, 'website/home.html')
