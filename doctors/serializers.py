from rest_framework import serializers
from .models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Doctor
        fields = ("id", "created_by", "name", "specialization", "email", "phone", "experience_years", "created_at", "updated_at")
        read_only_fields = ("id", "created_by", "created_at", "updated_at")

    def validate_experience_years(self, value):
        if value > 70:
            raise serializers.ValidationError("Experience cannot exceed 70 years.")
        return value
