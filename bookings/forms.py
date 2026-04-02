"""
Forms for the StorageLab Booking Portal.
Handles data input validation and security checks for lab provisioning.
"""
from django import forms
from django.utils import timezone
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    """
    Form for creating and editing storage lab provisioning instances.
    Includes security validation for dates and slot collisions.
    """
    class Meta:
        """Metadata to link AppointmentForm to the Appointment model."""
        model = Appointment
        # Fields required for a professional lab booking
        fields = ['admin_name', 'admin_email', 'date', 'start_time', 'end_time']

        # Widgets enable the professional browser-native date/time pickers
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'start_time': forms.TimeInput(format='%H:%M', attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'end_time': forms.TimeInput(format='%H:%M', attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'admin_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full name'
            }),
            'admin_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'name@college.ie'
            }),
        }

    def clean_date(self):
        """Security Check: Prevent provisioning for a past date."""
        selected_date = self.cleaned_data.get('date')
        if selected_date and selected_date < timezone.now().date():
            raise forms.ValidationError(
                "Security Error: Provisioning date cannot be in the past."
            )
        return selected_date

    def clean(self):
        """
        Advanced Security: Prevents double-booking logic (Concurrency Control).
        Ensures that lab resources are not over-provisioned.
        """
        cleaned_data = super().clean()
        selected_date = cleaned_data.get("date")
        start = cleaned_data.get("start_time")
        end = cleaned_data.get("end_time")

        # Get the service associated with the instance (Crucial for Edit view)
        service = getattr(self.instance, 'service', None)

        if all([selected_date, start, end, service]):
            # Check for overlapping slots in the database
            # Logic: (StartA < EndB) AND (EndA > StartB)
            exists = Appointment.objects.filter(
                service=service,
                date=selected_date,
                start_time__lt=end,
                end_time__gt=start
            ).exclude(pk=self.instance.pk).exists()

            if exists:
                error_msg = (
                    f"Conflict Detected: This time slot for {service.name} "
                    "is already reserved. Please select a different time or date."
                )
                raise forms.ValidationError(error_msg)

        # Basic logic: End time must be after Start time
        if start and end and end <= start:
            raise forms.ValidationError("Security Error: End time must be after start time.")

        return cleaned_data
    