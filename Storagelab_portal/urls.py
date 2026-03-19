from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # This line below is the "Master Switch" that connects your app urls to the project
    path('', include('bookings.urls')), 
]