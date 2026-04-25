"""URL configuration for games app."""
from django.urls import path

from .views import (
    CensorshipRecordListCreateView,
    GameActivityListCreateView,
    GameListCreateView,
    GameRetrieveUpdateDestroyView,
    GameVersionListCreateView,
)

urlpatterns = [
    path("", GameListCreateView.as_view(), name="game-list"),
    path("<int:pk>/", GameRetrieveUpdateDestroyView.as_view(), name="game-detail"),
    path("<int:game_pk>/versions/", GameVersionListCreateView.as_view(), name="game-versions"),
    path("<int:game_pk>/activities/", GameActivityListCreateView.as_view(), name="game-activities"),
    path("<int:game_pk>/censorship/", CensorshipRecordListCreateView.as_view(), name="game-censorship"),
]
