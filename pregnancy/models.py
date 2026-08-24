
# Create your models here.
from django.conf import settings
from django.db import models

class Pregnancy(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    due_date = models.DateField()
    start_date = models.DateField()

    def __str__(self):
        return f"{self.user}'s pregnancy"

class KickSection(models.Model):
    pregnancy = models.ForeignKey(Pregnancy, on_delete=models.CASCADE, related_name="kick_sessions")
    started_at = models.DateTimeField(auto_now_add=True)
    kick_count = models.PositiveIntegerField(default=0)
    duration_seconds = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"Kick session for {self.pregnancy.user}"

class Appointment(models.Model):
    pregnancy = models.ForeignKey(Pregnancy, on_delete=models.CASCADE, related_name="appointments")
    doctor_name = models.CharField(max_length=101)
    appointment_type = models.CharField(max_length=101)
    date_time = models.DateTimeField()
    is_upcoming = models.BooleanField(default=True)

    def __str__(self):
        return f"Appointment with {self.doctor_name} on {self.date_time.strftime('%Y-%m-%d')}"

class Medication(models.Model):
    pregnancy = models.ForeignKey(Pregnancy, on_delete=models.CASCADE, related_name="medications")
    name = models.CharField(max_length=101)
    dosage = models.CharField(max_length=50)
    frequency = models.CharField(max_length=50)
    time_of_day = models.TimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.dosage}"

    