"""
Views for the StorageLab Booking Portal.
Handles Authentication, Dashboard display, and CRUD operations for lab provisioning.
"""
# pylint: disable=no-member

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.core.exceptions import ValidationError
from .forms import AppointmentForm
from .models import Service, Appointment

# --- LANDING PAGE ---

def welcome(request):
    """The landing page of the StorageLab Portal."""
    return render(request, 'bookings/welcome.html')

# --- AUTHENTICATION VIEWS ---

def signup_view(request):
    """Handles new user registration."""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'bookings/signup.html', {'form': form})

def login_view(request):
    """Handles user login authentication."""
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'bookings/login.html', {'form': form})

def logout_view(request):
    """Logs out the current user and redirects to the landing page."""
    if request.method in ['POST', 'GET']:
        logout(request)
    return redirect('welcome')

# --- DASHBOARD & CRUD VIEWS ---

@login_required
def home(request):
    """Renders the dashboard with all available storage labs."""
    services = Service.objects.all()
    return render(request, 'bookings/home.html', {'services': services})

@login_required
def booking_list(request):
    """Renders the history of lab instances (CRUD: Read)."""
    bookings = Appointment.objects.all().order_by('-date')
    return render(request, 'bookings/booking_list.html', {'bookings': bookings})

@login_required
def book_appointment(request, service_id):
    """Handles the 'Create' part of CRUD with Conflict Validation."""
    service = get_object_or_404(Service, id=service_id)

    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            try:
                appointment = form.save(commit=False)
                appointment.user = request.user
                appointment.service = service

                # Triggers clean() in models.py.
                # Note: model.save() calls full_clean() based on our previous update.
                appointment.save()

                messages.success(request, f"Success! {service.name} provisioning started.")
                return redirect('booking_list')
            except ValidationError as val_err:
                # FIX: Passing 'e' instead of 'e.message' avoids the AttributeError
                form.add_error(None, val_err)
        else:
            messages.error(request, "Validation Failed: Please check your inputs.")
    else:
        form = AppointmentForm()

    return render(request, 'bookings/book_appointment.html', {
        'service': service,
        'form': form
    })

@login_required
def edit_booking(request, booking_id):
    """CRUD: Update lab provisioning with RBAC checks[cite: 78, 314]."""
    booking = get_object_or_404(Appointment, id=booking_id)

    # Security: Verify ownership or admin status before allowing edit
    if not (booking.user == request.user or request.user.is_superuser):
        messages.error(request, "Security Alert: Access Denied.")
        return redirect('booking_list')

    if request.method == "POST":
        form = AppointmentForm(request.POST, instance=booking)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Lab details updated successfully.")
                return redirect('booking_list')
            except ValidationError as val_err:
                form.add_error(None, val_err)
    else:
        # Pre-fills the form with existing data for the user to edit
        form = AppointmentForm(instance=booking)

    return render(request, 'bookings/edit_booking.html', {
        'form': form,
        'booking': booking
    })

@login_required
def delete_booking(request, booking_id):
    """Removes a lab instance from the database (CRUD: Delete) with RBAC."""
    booking = get_object_or_404(Appointment, id=booking_id)

    is_owner = booking.user == request.user
    is_admin = request.user.is_superuser

    if is_owner or is_admin:
        service_name = booking.service.name
        booking.delete()

        if is_admin and not is_owner:
            messages.warning(request, f"Admin Action: Lab {service_name} decommissioned.")
        else:
            messages.warning(request, f"Success: {service_name} decommissioned.")
        return redirect('booking_list')

    messages.error(request, "Access Denied: You cannot delete this lab.")
    return redirect('booking_list')
