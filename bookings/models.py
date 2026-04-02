"""
Models for the StorageLab Booking Portal.
Defines the structure for Storage Services and User Lab Appointments.
"""
# pylint: disable=no-member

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

    # --- FIELDS FOR SLOT TIMING ---
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    admin_name = models.CharField(max_length=100)
    admin_email = models.EmailField()
    date = models.DateField()

    # Main slot time plus start and end for duration
    # Changed to null=True, blank=True so the button doesn't get stuck
    time = models.TimeField(null=True, blank=True)
    start_time = models.TimeField(null=True, blank=True)
    end_time = models.TimeField(null=True, blank=True)

    # --- AUDIT TRAIL ---
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        """
        Custom Validation: Ensures no two users can book the same
        Service, Date, and Time combination.
        """
        if not hasattr(self, 'service') or self.service is None:
            return

        conflict_exists = Appointment.objects.filter(
            service=self.service,
            date=self.date,
            time=self.time
        ).exclude(pk=self.pk).exists()

        if conflict_exists:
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
