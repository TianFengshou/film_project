"""Serializers for films app."""
from rest_framework import serializers

from .models import Copyright, Film, FilmScript, Genre


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ["id", "name", "name_en"]


class FilmListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for film list views."""

    genres = GenreSerializer(many=True, read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    film_type_display = serializers.CharField(source="get_film_type_display", read_only=True)

    class Meta:
        model = Film
        fields = [
            "id",
            "title",
            "title_en",
            "film_type",
            "film_type_display",
            "genres",
            "status",
            "status_display",
            "director",
            "release_date",
            "rating",
            "poster",
        ]


class FilmDetailSerializer(serializers.ModelSerializer):
    """Full serializer for film detail views."""

    genres = GenreSerializer(many=True, read_only=True)
    genre_ids = serializers.PrimaryKeyRelatedField(
        queryset=Genre.objects.all(), many=True, write_only=True, source="genres"
    )
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    film_type_display = serializers.CharField(source="get_film_type_display", read_only=True)

    class Meta:
        model = Film
        fields = [
            "id",
            "title",
            "title_en",
            "film_type",
            "film_type_display",
            "genres",
            "genre_ids",
            "synopsis",
            "director",
            "cast",
            "status",
            "status_display",
            "budget",
            "actual_cost",
            "box_office",
            "release_date",
            "duration_minutes",
            "rating",
            "poster",
            "trailer_url",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class FilmScriptSerializer(serializers.ModelSerializer):
    review_status_display = serializers.CharField(source="get_review_status_display", read_only=True)

    class Meta:
        model = FilmScript
        fields = [
            "id",
            "film",
            "version",
            "author",
            "file",
            "review_status",
            "review_status_display",
            "reviewer_notes",
            "submitted_at",
            "created_at",
        ]
        read_only_fields = ["id", "review_status", "reviewer_notes", "created_at"]


class CopyrightSerializer(serializers.ModelSerializer):
    license_type_display = serializers.CharField(source="get_license_type_display", read_only=True)

    class Meta:
        model = Copyright
        fields = [
            "id",
            "film",
            "license_type",
            "license_type_display",
            "rights_holder",
            "license_start",
            "license_end",
            "territory",
            "royalty_rate",
            "notes",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]
