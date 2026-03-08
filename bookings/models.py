from django.db import models

class Appointment(models.Model):
    customer_name = models.CharField(max_length=100)
    service_type = models.CharField(max_length=50)
    appointment_date = models.DateTimeField()

    def __str__(self):
        return f"{self.customer_name} - {self.service_type}"
    
class Service(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    duration_minutes = models.IntegerField(default=30)

    def __str__(self):
        return self.name