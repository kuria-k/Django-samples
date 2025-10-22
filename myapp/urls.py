from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('gallary/', views.gallary, name='gallary'),
    path('contact/', views.contact, name='contact'),
]