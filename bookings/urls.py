"""
URL Configuration for the StorageLab Portal.
Maps user requests to the appropriate views for the Bookings application.
"""
from django.urls import path
from . import views

urlpatterns = [
    # 1. Welcome Page (The Root)
    path('', views.welcome, name='welcome'),

    # 2. Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # 3. Dashboard and Bookings
    path('dashboard/', views.home, name='home'),
    path('bookings/', views.booking_list, name='booking_list'),

    # 4. Booking Actions (Create, Edit, Delete)
    path('book/<int:service_id>/', views.book_appointment, name='book_appointment'),
    path('edit/<int:booking_id>/', views.edit_booking, name='edit_booking'),
    path('delete/<int:booking_id>/', views.delete_booking, name='delete_booking'),
]
