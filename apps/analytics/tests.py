"""Tests for analytics app."""
from decimal import Decimal

from django.test import TestCase

from apps.films.models import Film
from apps.games.models import Game

from .models import FilmDailyStats, GameDailyStats, RevenueReport


class RevenueReportTests(TestCase):
    def setUp(self):
        self.report = RevenueReport.objects.create(
            report_type=RevenueReport.ReportType.TOTAL,
            year=2024,
            month=1,
            gross_revenue=Decimal("1000.00"),
            operating_cost=Decimal("600.00"),
            net_profit=Decimal("400.00"),
        )

    def test_report_str(self):
        self.assertEqual(str(self.report), "综合 2024-01")

    def test_profit_margin_in_serializer(self):
        from .serializers import RevenueReportSerializer

        serializer = RevenueReportSerializer(instance=self.report)
        self.assertEqual(serializer.data["profit_margin"], 40.0)


class FilmDailyStatsTests(TestCase):
    def setUp(self):
        self.film = Film.objects.create(title="测试电影", film_type=Film.FilmType.MOVIE)

    def test_film_daily_stats_creation(self):
        import datetime

        stats = FilmDailyStats.objects.create(
            film=self.film,
            date=datetime.date(2024, 1, 1),
            views=10000,
            revenue=Decimal("5000.00"),
        )
        self.assertEqual(stats.views, 10000)
        self.assertEqual(str(stats), "测试电影 - 2024-01-01")
