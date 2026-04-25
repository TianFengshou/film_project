"""Views for games app."""
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, permissions

from .models import CensorshipRecord, Game, GameActivity, GameVersion
from .serializers import (
    CensorshipRecordSerializer,
    GameActivitySerializer,
    GameDetailSerializer,
    GameListSerializer,
    GameVersionSerializer,
)


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff


class GameListCreateView(generics.ListCreateAPIView):
    queryset = Game.objects.all()
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["genre", "platform", "status"]
    search_fields = ["name", "name_en", "description", "developer"]
    ordering_fields = ["launch_date", "created_at"]

    def get_serializer_class(self):
        if self.request.method == "GET":
            return GameListSerializer
        return GameDetailSerializer


class GameRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Game.objects.all()
    serializer_class = GameDetailSerializer
    permission_classes = [IsAdminOrReadOnly]


class GameVersionListCreateView(generics.ListCreateAPIView):
    serializer_class = GameVersionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return GameVersion.objects.filter(game_id=self.kwargs["game_pk"])

    def perform_create(self, serializer):
        game = get_object_or_404(Game, pk=self.kwargs["game_pk"])
        serializer.save(game=game)


class GameActivityListCreateView(generics.ListCreateAPIView):
    serializer_class = GameActivitySerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        return GameActivity.objects.filter(game_id=self.kwargs["game_pk"])

    def perform_create(self, serializer):
        game = get_object_or_404(Game, pk=self.kwargs["game_pk"])
        serializer.save(game=game)


class CensorshipRecordListCreateView(generics.ListCreateAPIView):
    serializer_class = CensorshipRecordSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_queryset(self):
        return CensorshipRecord.objects.filter(game_id=self.kwargs["game_pk"])

    def perform_create(self, serializer):
        game = get_object_or_404(Game, pk=self.kwargs["game_pk"])
        serializer.save(game=game)
