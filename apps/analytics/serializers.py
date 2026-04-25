"""Serializers for analytics app."""
from rest_framework import serializers

from .models import FilmDailyStats, GameDailyStats, RevenueReport


class FilmDailyStatsSerializer(serializers.ModelSerializer):
    film_title = serializers.CharField(source="film.title", read_only=True)

    class Meta:
        model = FilmDailyStats
        fields = [
            "id",
            "film",
            "film_title",
            "date",
            "views",
            "unique_viewers",
            "completion_rate",
            "new_ratings",
            "revenue",
        ]
        read_only_fields = ["id"]


class GameDailyStatsSerializer(serializers.ModelSerializer):
    game_name = serializers.CharField(source="game.name", read_only=True)

    class Meta:
        model = GameDailyStats
        fields = [
            "id",
            "game",
            "game_name",
            "date",
            "dau",
            "new_users",
            "revenue",
            "paying_users",
            "arpu",
            "retention_day1",
            "retention_day7",
            "retention_day30",
        ]
        read_only_fields = ["id"]


class RevenueReportSerializer(serializers.ModelSerializer):
    report_type_display = serializers.CharField(source="get_report_type_display", read_only=True)
    profit_margin = serializers.SerializerMethodField()

    class Meta:
        model = RevenueReport
        fields = [
            "id",
            "report_type",
            "report_type_display",
            "year",
            "month",
            "gross_revenue",
            "operating_cost",
            "net_profit",
            "profit_margin",
            "notes",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def get_profit_margin(self, obj):
        if obj.gross_revenue and obj.gross_revenue > 0:
            return round(float(obj.net_profit / obj.gross_revenue) * 100, 2)
        return 0.0
