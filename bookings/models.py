from django.db import models
from django.contrib.auth.models import User

PLATFORM_CHOICES = [
    ('NetApp', 'NetApp ONTAP'),
    ('DellEMC', 'Dell EMC PowerStore'),
    ('Pure', 'Pure Storage FlashArray'),
    ('HPE', 'HPE Nimble/Alletra'),
    ('IBM', 'IBM FlashSystem'),
]

class Service(models.Model):
    name = models.CharField(max_length=100, verbose_name="Storage Lab Name")
    platform = models.CharField(max_length=20, choices=PLATFORM_CHOICES, default='NetApp', verbose_name="Storage Platform")
    description = models.TextField(verbose_name="Lab Configuration Details")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Credit Cost")
    duration = models.IntegerField(help_text="Duration in minutes", verbose_name="Lab Time")

    def __str__(self):
        return f"{self.name} ({self.platform})"

class Appointment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)  # ← ADD THIS
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    admin_name = models.CharField(max_length=100, verbose_name="Admin Name")
    admin_email = models.EmailField(verbose_name="Admin Email")
    date = models.DateField()
    time = models.TimeField()

    def __str__(self):
        return f"{self.admin_name} - {self.service.name} on {self.date}"