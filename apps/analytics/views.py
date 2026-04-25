"""Views for analytics app."""
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, generics, permissions

from .models import FilmDailyStats, GameDailyStats, RevenueReport
from .serializers import FilmDailyStatsSerializer, GameDailyStatsSerializer, RevenueReportSerializer


class FilmDailyStatsListView(generics.ListCreateAPIView):
    queryset = FilmDailyStats.objects.select_related("film").all()
    serializer_class = FilmDailyStatsSerializer
    permission_classes = [permissions.IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ["film", "date"]
    ordering_fields = ["date", "views", "revenue"]


class GameDailyStatsListView(generics.ListCreateAPIView):
    queryset = GameDailyStats.objects.select_related("game").all()
    serializer_class = GameDailyStatsSerializer
    permission_classes = [permissions.IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ["game", "date"]
    ordering_fields = ["date", "dau", "revenue"]


class RevenueReportListCreateView(generics.ListCreateAPIView):
    queryset = RevenueReport.objects.all()
    serializer_class = RevenueReportSerializer
    permission_classes = [permissions.IsAdminUser]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ["report_type", "year", "month"]
    ordering_fields = ["year", "month", "gross_revenue"]


class RevenueReportDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = RevenueReport.objects.all()
    serializer_class = RevenueReportSerializer
    permission_classes = [permissions.IsAdminUser]
