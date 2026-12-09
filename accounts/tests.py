from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

User = get_user_model()

class AuthenticationTests(APITestCase):
    def test_register_and_login(self):
        response = self.client.post("/api/auth/register/", {
            "name": "Test User", "email": "test@example.com",
            "password": "StrongPass!234"
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(email="test@example.com").exists())
        response = self.client.post("/api/auth/login/", {
            "email": "TEST@EXAMPLE.COM", "password": "StrongPass!234"
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

    def test_registration_normalizes_email_and_rejects_duplicates(self):
        payload = {
            "name": "Another User", "email": "TEST.User@EXAMPLE.COM",
            "password": "StrongPass!234"
        }
        response = self.client.post("/api/auth/register/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(email="test.user@example.com").exists())
        payload["email"] = "TEST.USER@EXAMPLE.COM"
        response = self.client.post("/api/auth/register/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
