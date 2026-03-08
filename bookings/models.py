from django.db import models

class Appointment(models.Model):
    customer_name = models.CharField(max_length=100)
    service_type = models.CharField(max_length=50)
    appointment_date = models.DateTimeField()

    def __str__(self):
        return f"{self.customer_name} - {self.service_type}"