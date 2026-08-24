from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Pregnancy, KickSection, Appointment, Medication
from .serializers import (
    PregnancySerializer,
    KickSectionSerializer,
    AppointmentSerializer,
    MedicationSerializer
)

class PregnancyViewSet(viewsets.ModelViewSet):
    queryset = Pregnancy.objects.all()
    serializer_class = PregnancySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Повертає дані вагітності тільки для поточного авторизованого користувача
        return Pregnancy.objects.filter(user=self.request.user)

class KickSectionViewSet(viewsets.ModelViewSet):
    queryset = KickSection.objects.all()
    serializer_class = KickSectionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return KickSection.objects.filter(pregnancy__user=self.request.user)

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Appointment.objects.filter(pregnancy__user=self.request.user)

class MedicationViewSet(viewsets.ModelViewSet):
    queryset = Medication.objects.all()
    serializer_class = MedicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Medication.objects.filter(pregnancy__user=self.request.user)
