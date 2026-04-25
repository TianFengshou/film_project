"""Tests for films app."""
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.users.models import User

from .models import Film, Genre


class FilmTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(username="admin", password="adminpass")
        self.genre = Genre.objects.create(name="剧情", name_en="Drama")
        self.film = Film.objects.create(
            title="测试电影",
            film_type=Film.FilmType.MOVIE,
            status=Film.Status.RELEASED,
            director="测试导演",
        )

    def test_list_films_unauthenticated(self):
        url = reverse("film-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_create_film_requires_admin(self):
        url = reverse("film-list")
        data = {"title": "新电影", "film_type": Film.FilmType.MOVIE, "genre_ids": []}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_film_as_admin(self):
        self.client.force_authenticate(user=self.admin)
        url = reverse("film-list")
        data = {"title": "新电影", "film_type": Film.FilmType.TV_SERIES, "genre_ids": []}
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["title"], "新电影")

    def test_retrieve_film(self):
        url = reverse("film-detail", kwargs={"pk": self.film.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], "测试电影")


class GenreTests(APITestCase):
    def test_list_genres(self):
        Genre.objects.create(name="动作", name_en="Action")
        url = reverse("genre-list")
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
