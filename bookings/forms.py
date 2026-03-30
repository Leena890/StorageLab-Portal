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
        fields = ['admin_name', 'admin_email', 'date', 'time', 'start_time', 'end_time']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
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
        """Advanced Security: Prevents double-booking of the same lab slot."""
        cleaned_data = super().clean()
        selected_date = cleaned_data.get("date")
        selected_time = cleaned_data.get("time")

        # Use the service attached to the form instance
        service = getattr(self.instance, 'service', None)

        if selected_date and selected_time and service:
            # Check the database for collisions
            exists = Appointment.objects.filter(
                service=service,
                date=selected_date,
                time=selected_time
            ).exists()

            if exists:
                error_msg = (
                    f"Conflict Detected: This time slot for {service.name} "
                    "is already reserved. Please select a different time or date."
                )
                raise forms.ValidationError(error_msg)

        return cleaned_data
