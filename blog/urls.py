from django.urls import path
from .views import *
urlpatterns = [
    path('', index, name='index'),
    path('about/', about, name='about'),
    path('contact/', contact_view, name='contact'),
    path('service/', service, name='service'),
    path('team/', team, name='team'),
    path('menu/', menu, name='menu'),
    path('testimonial/', testimonial, name='testimonial'),
]