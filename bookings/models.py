"""
Models for the StorageLab Booking Portal.
Defines the structure for Storage Services and User Lab Appointments.
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class Service(models.Model):
    """Represents the available storage labs (e.g., NetApp, Dell)."""
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return str(self.name)

class Appointment(models.Model):
    """Represents a lab provisioning instance (The 'Booking')."""

    # --- RBAC KEY: Link each booking to a specific user ---
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="appointments"
    )

    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    admin_name = models.CharField(max_length=100)
    admin_email = models.EmailField()
    date = models.DateField()
    time = models.TimeField()

    # --- AUDIT TRAIL ---
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        """
        Custom Validation: Ensures no two users can book the same
        Service, Date, and Time combination.
        """
        # 1. Ensure the service is attached to the form instance
        if not hasattr(self, 'service') or self.service is None:
            return

        # 2. Search for any existing booking that matches this slot
        # Broken into multiple lines to stay under the 100-character limit
        conflict_exists = Appointment.objects.filter(
            service=self.service,
            date=self.date,
            time=self.time
        ).exclude(pk=self.pk).exists()

        if conflict_exists:
            # Fixed the syntax error here and formatted for Pylint
            error_msg = (
                f"Conflict Detected: The slot for {self.service.name} "
                f"on {self.date} at {self.time} is already taken. "
                "Please book some other slot."
            )
            raise ValidationError(error_msg)

    def save(self, *args, **kwargs):
        """Overrides save to ensure the 'clean' validation is performed."""
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.admin_name} - {self.service.name} ({self.date} {self.time})"
