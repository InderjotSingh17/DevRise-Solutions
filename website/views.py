"""
Views for website app - Fixed version with proper error handling
"""
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods
from .models import ContactSubmission
from .forms import ContactForm
import logging

logger = logging.getLogger(__name__)


def home(request):
    """Render the home page."""
    return render(request, 'website/home.html')


def about(request):
    """Render the about page."""
    return render(request, 'website/about.html')


def services(request):
    """Render the services page."""
    return render(request, 'website/services.html')


def industries(request):
    """Render the industries page."""
    return render(request, 'website/industries.html')


def insights(request):
    """Render the insights page."""
    return render(request, 'website/insights.html')


def careers(request):
    """Render the careers page."""
    return render(request, 'website/careers.html')


@csrf_protect
@require_http_methods(["GET", "POST"])
def contact(request):
    """Handle contact form page and submissions."""
    
    if request.method == 'POST':
        # Check if it's an AJAX request
        is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
        
        # Log the incoming data for debugging
        logger.info(f"Contact form submitted: {request.POST}")
        
        form = ContactForm(request.POST)
        
        if form.is_valid():
            try:
                # Save the submission
                submission = form.save()
                logger.info(f"Contact form saved successfully: {submission.id}")
                
                success_msg = 'Thank you for contacting us! We will get back to you soon.'
                
                if is_ajax:
                    return JsonResponse({
                        'success': True,
                        'message': success_msg
                    })
                else:
                    return render(request, 'website/contact.html', {
                        'success_message': success_msg
                    })
            
            except Exception as e:
                logger.error(f"Error saving contact form: {str(e)}", exc_info=True)
                error_msg = f'An error occurred while saving your message: {str(e)}'
                
                if is_ajax:
                    return JsonResponse({
                        'success': False,
                        'message': error_msg
                    }, status=500)
                else:
                    return render(request, 'website/contact.html', {
                        'error_message': error_msg,
                        'form': form
                    })
        else:
            # Form validation failed
            logger.warning(f"Contact form validation failed: {form.errors}")
            errors = form.errors.as_json()
            
            if is_ajax:
                return JsonResponse({
                    'success': False,
                    'message': 'Please check your form and try again.',
                    'errors': errors
                }, status=400)
            else:
                return render(request, 'website/contact.html', {
                    'error_message': 'Please check your form and try again.',
                    'form': form
                })
    
    # GET request - show the contact page
    form = ContactForm()
    return render(request, 'website/contact.html', {'form': form})