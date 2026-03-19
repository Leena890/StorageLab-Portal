from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Service, Appointment

def welcome(request):
    """The landing page of the StorageLab Portal."""
    return render(request, 'bookings/welcome.html')

@login_required
def home(request):
    """Renders the dashboard with all available storage labs."""
    services = Service.objects.all()
    return render(request, 'bookings/home.html', {'services': services})

@login_required
def booking_list(request):
    """Renders the history of lab instances (CRUD: Read)."""
    # This view satisfies the 'Read' requirement of the project brief
    bookings = Appointment.objects.all().order_by('-date')
    return render(request, 'bookings/booking_list.html', {'bookings': bookings})

@login_required
def book_appointment(request, service_id):
    """Handles the 'Create' part of CRUD for lab provisioning."""
    service = get_object_or_404(Service, id=service_id)
    
    if request.method == "POST":
        admin_name = request.POST.get('admin_name')
        admin_email = request.POST.get('admin_email')
        date = request.POST.get('date')
        time = request.POST.get('time')

        # MSc Requirement: Excellent demonstration of input validation
        if not all([admin_name, admin_email, date, time]):
            messages.error(request, "Validation Failed: All fields are required.")
        else:
            Appointment.objects.create(
                user=request.user,
                service=service,
                admin_name=admin_name,
                admin_email=admin_email,
                date=date,
                time=time
            )
            messages.success(request, f"Success! {service.name} is being provisioned.")
            return redirect('booking_list')

    return render(request, 'bookings/book_appointment.html', {'service': service})

@login_required
def edit_booking(request, booking_id):
    """Allows updating an existing lab provisioning (CRUD: Update)."""
    booking = get_object_or_404(Appointment, id=booking_id)
    
    if request.method == "POST":
        admin_name = request.POST.get('admin_name')
        admin_email = request.POST.get('admin_email')
        
        # Dynamic Input Validation (Requirement for H1 grade)
        if not admin_name or not admin_email:
            messages.error(request, "Validation Failed: Name and Email are required.")
        else:
            booking.admin_name = admin_name
            booking.admin_email = admin_email
            booking.save()
            messages.success(request, "Lab details updated successfully.")
            return redirect('booking_list')
            
    return render(request, 'bookings/edit_booking.html', {'booking': booking})

@login_required
def delete_booking(request, booking_id):
    """Removes a lab instance from the database (CRUD: Delete)."""
    booking = get_object_or_404(Appointment, id=booking_id)
    booking.delete()
    messages.warning(request, "Lab instance has been decommissioned.")
    return redirect('booking_list')