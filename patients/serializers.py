from rest_framework import serializers
from .models import Patient

class PatientSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Patient
        fields = ("id", "user", "name", "age", "gender", "phone", "address", "created_at", "updated_at")
        read_only_fields = ("id", "user", "created_at", "updated_at")

    def validate_age(self, value):
        if not 0 <= value <= 120:
            raise serializers.ValidationError("Age must be between 0 and 120.")
        return value
