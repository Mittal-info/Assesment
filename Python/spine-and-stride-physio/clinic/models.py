from django.db import models

class TreatmentType(models.Model):
    type_no = models.PositiveSmallIntegerField(unique=True)
    name = models.CharField(max_length=80)
    description = models.TextField(blank=True)
    rate_description = models.CharField(max_length=180)
    max_sessions = models.PositiveSmallIntegerField()

    class Meta:
        ordering = ["type_no"]

    def __str__(self):
        return f"{self.type_no} - {self.name}"


class Service(models.Model):
    code = models.PositiveSmallIntegerField(unique=True)
    name = models.CharField(max_length=120)
    treatment_type = models.ForeignKey(TreatmentType, on_delete=models.PROTECT, related_name="services")

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} - {self.name}"


class Booking(models.Model):
    STATUS_BOOKED = "Booked"
    STATUS_DONE = "Done"
    STATUS_CANCELLED = "Cancelled"
    STATUS_CHOICES = [
        (STATUS_BOOKED, "Booked"),
        (STATUS_DONE, "Done"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    service = models.ForeignKey(Service, on_delete=models.PROTECT, related_name="bookings")
    date = models.DateField()
    quantity = models.PositiveSmallIntegerField()
    home_visit = models.BooleanField(default=False)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default=STATUS_BOOKED)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"Booking {self.pk} - {self.name}"
