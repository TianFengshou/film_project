"""Tests for users app."""
from django.test import TestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import User


class UserRegistrationTests(APITestCase):
    def test_register_user_success(self):
        url = reverse("user-register")
        data = {
            "username": "testuser",
            "email": "test@example.com",
            "phone": "13800138000",
            "password": "StrongPass123!",
            "password_confirm": "StrongPass123!",
        }
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(User.objects.get().username, "testuser")

    def test_register_password_mismatch(self):
        url = reverse("user-register")
        data = {
            "username": "testuser2",
            "email": "test2@example.com",
            "password": "StrongPass123!",
            "password_confirm": "WrongPass456!",
        }
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class UserProfileTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="profileuser", password="TestPass123!")

    def test_profile_requires_authentication(self):
        url = reverse("user-profile")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_profile_authenticated(self):
        self.client.force_authenticate(user=self.user)
        url = reverse("user-profile")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "profileuser")


class UserModelTests(TestCase):
    def test_membership_level_default(self):
        user = User.objects.create_user(username="newuser", password="pass")
        self.assertEqual(user.membership_level, User.MembershipLevel.REGULAR)

    def test_is_vip_false_by_default(self):
        user = User.objects.create_user(username="viptest", password="pass")
        self.assertFalse(user.is_vip)
