from rest_framework import serializers
from .models import PatientDoctorMapping
from doctors.models import Doctor

class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source="patient.name", read_only=True)
    doctor_name = serializers.CharField(source="doctor.name", read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ("id", "patient", "patient_name", "doctor", "doctor_name", "assigned_by", "assigned_at")
        read_only_fields = ("id", "assigned_by", "assigned_at", "patient_name", "doctor_name")

    def validate(self, attrs):
        request = self.context["request"]
        patient = attrs.get("patient", getattr(self.instance, "patient", None))
        doctor = attrs.get("doctor", getattr(self.instance, "doctor", None))
        if patient and patient.user_id != request.user.id:
            raise serializers.ValidationError({"patient": "You can only assign doctors to your own patients."})
        if doctor and not Doctor.objects.filter(pk=doctor.pk).exists():
            raise serializers.ValidationError({"doctor": "Selected doctor does not exist."})
        if patient and doctor and PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor).exclude(pk=getattr(self.instance, "pk", None)).exists():
            raise serializers.ValidationError({"non_field_errors": ["This doctor is already assigned to this patient."]})
        return attrs
