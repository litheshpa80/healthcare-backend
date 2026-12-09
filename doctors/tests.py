from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Doctor

User = get_user_model()

class DoctorAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(email="docowner@example.com", name="Owner", password="StrongPass!234")
        self.other = User.objects.create_user(email="docother@example.com", name="Other", password="StrongPass!234")
        self.client.force_authenticate(self.user)

    def payload(self):
        return {"name": "Meera", "specialization": "Cardiology", "email": "meera@example.com", "phone": "9876543210", "experience_years": 10}

    def test_create_and_list_doctors(self):
        response = self.client.post("/api/doctors/", self.payload(), format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["created_by"], self.user.id)
        self.assertEqual(self.client.get("/api/doctors/").status_code, status.HTTP_200_OK)

    def test_only_creator_can_delete_doctor(self):
        doctor = Doctor.objects.create(created_by=self.other, **self.payload())
        response = self.client.delete(f"/api/doctors/{doctor.id}/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_creator_can_update_and_delete_doctor(self):
        doctor = Doctor.objects.create(created_by=self.user, **self.payload())
        data = self.payload()
        data["name"] = "Updated Doctor"
        response = self.client.put(f"/api/doctors/{doctor.id}/", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        response = self.client.delete(f"/api/doctors/{doctor.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_authenticated_user_can_retrieve_doctor_detail(self):
        doctor = Doctor.objects.create(created_by=self.other, **self.payload())
        response = self.client.get(f"/api/doctors/{doctor.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["specialization"], "Cardiology")
