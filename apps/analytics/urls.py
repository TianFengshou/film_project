"""URL configuration for analytics app."""
from django.urls import path

from .views import FilmDailyStatsListView, GameDailyStatsListView, RevenueReportDetailView, RevenueReportListCreateView

urlpatterns = [
    path("film-stats/", FilmDailyStatsListView.as_view(), name="film-daily-stats"),
    path("game-stats/", GameDailyStatsListView.as_view(), name="game-daily-stats"),
    path("revenue/", RevenueReportListCreateView.as_view(), name="revenue-report-list"),
    path("revenue/<int:pk>/", RevenueReportDetailView.as_view(), name="revenue-report-detail"),
]
