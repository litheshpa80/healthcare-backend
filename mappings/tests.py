from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from patients.models import Patient
from doctors.models import Doctor
from .models import PatientDoctorMapping

User = get_user_model()

class MappingAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="mapowner@example.com", name="Owner", password="StrongPass!234")
        self.other = User.objects.create_user(email="mapother@example.com", name="Other", password="StrongPass!234")
        self.patient = Patient.objects.create(user=self.user, name="Patient", age=40, gender="F", phone="123", address="Bengaluru")
        self.other_patient = Patient.objects.create(user=self.other, name="Private", age=25, gender="M", phone="456", address="Mysuru")
        self.doctor = Doctor.objects.create(created_by=self.other, name="Doctor", specialization="General", email="doctor@example.com", phone="789", experience_years=5)
        self.client.force_authenticate(self.user)

    def test_assign_and_list_mapping(self):
        response = self.client.post("/api/mappings/", {"patient": self.patient.id, "doctor": self.doctor.id}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(self.client.get("/api/mappings/").data[0]["doctor"], self.doctor.id)
        self.assertEqual(self.client.get(f"/api/mappings/{self.patient.id}/").data[0]["doctor"], self.doctor.id)

    def test_cannot_assign_to_someone_elses_patient(self):
        response = self.client.post("/api/mappings/", {"patient": self.other_patient.id, "doctor": self.doctor.id}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_duplicate_assignment_is_rejected(self):
        PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor, assigned_by=self.user)
        response = self.client.post("/api/mappings/", {"patient": self.patient.id, "doctor": self.doctor.id}, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_delete_mapping_endpoint(self):
        mapping = PatientDoctorMapping.objects.create(patient=self.patient, doctor=self.doctor, assigned_by=self.user)
        response = self.client.delete(f"/api/mappings/{mapping.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(PatientDoctorMapping.objects.filter(pk=mapping.id).exists())

    def test_patient_mapping_lookup_does_not_expose_other_users_patients(self):
        response = self.client.get(f"/api/mappings/{self.other_patient.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
