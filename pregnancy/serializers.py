from rest_framework import serializers
from .models import Pregnancy, KickSection, Appointment, Medication

class KickSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = KickSection
        fields = '__all__'

class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = '__all__'

class MedicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medication
        fields = '__all__'

class PregnancySerializer(serializers.ModelSerializer):
    kick_sessions = KickSectionSerializer(many=True, read_only=True)
    appointments = AppointmentSerializer(many=True, read_only=True)
    medications = MedicationSerializer(many=True, read_only=True)

    class Meta:
        model = Pregnancy
        fields = ['id', 'user', 'due_date', 'start_date', 'kick_sessions', 'appointments', 'medications']
