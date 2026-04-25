"""Views for films app."""
import django_filters
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, permissions

from .models import Copyright, Film, FilmScript, Genre
from .serializers import (
    CopyrightSerializer,
    FilmDetailSerializer,
    FilmListSerializer,
    FilmScriptSerializer,
    GenreSerializer,
)


class IsAdminOrReadOnly(permissions.BasePermission):
    """Allow read access to all; write access to admin users only."""

    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff


class FilmFilter(django_filters.FilterSet):
    release_year = django_filters.NumberFilter(field_name="release_date", lookup_expr="year")
    min_rating = django_filters.NumberFilter(field_name="rating", lookup_expr="gte")

    class Meta:
        model = Film
        fields = ["film_type", "status", "genres", "director"]


class GenreListCreateView(generics.ListCreateAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer
    permission_classes = [IsAdminOrReadOnly]


class FilmListCreateView(generics.ListCreateAPIView):
    queryset = Film.objects.prefetch_related("genres").all()
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = FilmFilter
    search_fields = ["title", "title_en", "director", "cast", "synopsis"]
    ordering_fields = ["release_date", "rating", "created_at"]

    def get_serializer_class(self):
        if self.request.method == "GET":
            return FilmListSerializer
        return FilmDetailSerializer


class FilmRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Film.objects.prefetch_related("genres").all()
    serializer_class = FilmDetailSerializer
    permission_classes = [IsAdminOrReadOnly]


class FilmScriptListCreateView(generics.ListCreateAPIView):
    serializer_class = FilmScriptSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return FilmScript.objects.filter(film_id=self.kwargs["film_pk"])

    def perform_create(self, serializer):
        film = get_object_or_404(Film, pk=self.kwargs["film_pk"])
        serializer.save(film=film)


class CopyrightListCreateView(generics.ListCreateAPIView):
    serializer_class = CopyrightSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_queryset(self):
        return Copyright.objects.filter(film_id=self.kwargs["film_pk"])

    def perform_create(self, serializer):
        film = get_object_or_404(Film, pk=self.kwargs["film_pk"])
        serializer.save(film=film)
