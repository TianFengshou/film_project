"""Serializers for games app."""
from rest_framework import serializers

from .models import CensorshipRecord, Game, GameActivity, GameVersion


class GameListSerializer(serializers.ModelSerializer):
    genre_display = serializers.CharField(source="get_genre_display", read_only=True)
    platform_display = serializers.CharField(source="get_platform_display", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Game
        fields = [
            "id",
            "name",
            "name_en",
            "genre",
            "genre_display",
            "platform",
            "platform_display",
            "status",
            "status_display",
            "launch_date",
            "icon",
        ]


class GameDetailSerializer(serializers.ModelSerializer):
    genre_display = serializers.CharField(source="get_genre_display", read_only=True)
    platform_display = serializers.CharField(source="get_platform_display", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Game
        fields = "__all__"
        read_only_fields = ["id", "created_at", "updated_at"]


class GameVersionSerializer(serializers.ModelSerializer):
    class Meta:
        model = GameVersion
        fields = ["id", "game", "version_number", "release_notes", "released_at", "created_at"]
        read_only_fields = ["id", "created_at"]


class GameActivitySerializer(serializers.ModelSerializer):
    activity_type_display = serializers.CharField(source="get_activity_type_display", read_only=True)

    class Meta:
        model = GameActivity
        fields = [
            "id",
            "game",
            "name",
            "activity_type",
            "activity_type_display",
            "description",
            "start_time",
            "end_time",
            "is_active",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class CensorshipRecordSerializer(serializers.ModelSerializer):
    record_type_display = serializers.CharField(source="get_record_type_display", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = CensorshipRecord
        fields = [
            "id",
            "game",
            "record_type",
            "record_type_display",
            "status",
            "status_display",
            "authority",
            "submission_date",
            "approval_date",
            "approval_number",
            "notes",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]
