from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Patient

User = get_user_model()

class PatientAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="owner@example.com", name="Owner", password="StrongPass!234")
        self.other = User.objects.create_user(email="other@example.com", name="Other", password="StrongPass!234")
        self.client.force_authenticate(self.user)

    def payload(self):
        return {"name": "Ravi", "age": 35, "gender": "M", "phone": "9876543210", "address": "Bengaluru"}

    def test_create_and_list_own_patients(self):
        response = self.client.post("/api/patients/", self.payload(), format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["user"], self.user.id)
        self.assertEqual(self.client.get("/api/patients/").data[0]["name"], "Ravi")

    def test_user_cannot_retrieve_another_users_patient(self):
        patient = Patient.objects.create(user=self.other, name="Private", age=30, gender="F", phone="123", address="Private")
        response = self.client.get(f"/api/patients/{patient.id}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_invalid_age_is_rejected(self):
        data = self.payload()
        data["age"] = 150
        response = self.client.post("/api/patients/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_patient_can_be_updated_and_deleted(self):
        patient = Patient.objects.create(user=self.user, **self.payload())
        data = self.payload()
        data.update({"name": "Updated", "age": 31})
        response = self.client.put(f"/api/patients/{patient.id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        response = self.client.delete(f"/api/patients/{patient.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_patient_endpoints_require_authentication(self):
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/patients/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_owner_can_retrieve_patient_detail(self):
        patient = Patient.objects.create(user=self.user, **self.payload())
        response = self.client.get(f"/api/patients/{patient.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Ravi")
