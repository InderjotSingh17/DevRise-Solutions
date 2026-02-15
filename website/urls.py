"""
URL configuration for website app - UPDATED with all pages
"""
from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('industries/', views.industries, name='industries'),
    path('insights/', views.insights, name='insights'),
    path('careers/', views.careers, name='careers'),
    path('contact/', views.contact, name='contact'),
]