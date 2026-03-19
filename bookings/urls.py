from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),
    path('dashboard/', views.home, name='home'),
    path('bookings/', views.booking_list, name='booking_list'),
    
    # ADD THIS LINE to fix the error in home.html
    path('book/<int:service_id>/', views.book_appointment, name='book_appointment'),
    
    # Your existing Update and Delete paths
    path('edit/<int:booking_id>/', views.edit_booking, name='edit_booking'),
    path('delete/<int:booking_id>/', views.delete_booking, name='delete_booking'),
]