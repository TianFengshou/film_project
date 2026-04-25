"""Tests for games app."""
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.users.models import User

from .models import Game


class GameTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(username="admin", password="adminpass")
        self.game = Game.objects.create(
            name="测试游戏",
            genre=Game.Genre.RPG,
            platform=Game.Platform.MOBILE_ANDROID,
            status=Game.Status.LIVE,
        )

    def test_list_games_unauthenticated(self):
        url = reverse("game-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_game_requires_admin(self):
        url = reverse("game-list")
        data = {"name": "新游戏", "genre": Game.Genre.ACTION, "platform": Game.Platform.PC}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_game_as_admin(self):
        self.client.force_authenticate(user=self.admin)
        url = reverse("game-list")
        data = {"name": "新游戏", "genre": Game.Genre.ACTION, "platform": Game.Platform.PC}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_retrieve_game(self):
        url = reverse("game-detail", kwargs={"pk": self.game.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "测试游戏")
