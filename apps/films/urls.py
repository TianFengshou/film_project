"""URL configuration for films app."""
from django.urls import path

from .views import (
    CopyrightListCreateView,
    FilmListCreateView,
    FilmRetrieveUpdateDestroyView,
    FilmScriptListCreateView,
    GenreListCreateView,
)

urlpatterns = [
    path("genres/", GenreListCreateView.as_view(), name="genre-list"),
    path("", FilmListCreateView.as_view(), name="film-list"),
    path("<int:pk>/", FilmRetrieveUpdateDestroyView.as_view(), name="film-detail"),
    path("<int:film_pk>/scripts/", FilmScriptListCreateView.as_view(), name="film-scripts"),
    path("<int:film_pk>/copyrights/", CopyrightListCreateView.as_view(), name="film-copyrights"),
]
