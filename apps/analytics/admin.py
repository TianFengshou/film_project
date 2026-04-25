"""Admin configuration for analytics app."""
from django.contrib import admin

from .models import FilmDailyStats, GameDailyStats, RevenueReport


@admin.register(FilmDailyStats)
class FilmDailyStatsAdmin(admin.ModelAdmin):
    list_display = ["film", "date", "views", "unique_viewers", "completion_rate", "revenue"]
    list_filter = ["film"]
    date_hierarchy = "date"
    search_fields = ["film__title"]


@admin.register(GameDailyStats)
class GameDailyStatsAdmin(admin.ModelAdmin):
    list_display = ["game", "date", "dau", "new_users", "revenue", "paying_users", "arpu"]
    list_filter = ["game"]
    date_hierarchy = "date"
    search_fields = ["game__name"]


@admin.register(RevenueReport)
class RevenueReportAdmin(admin.ModelAdmin):
    list_display = ["report_type", "year", "month", "gross_revenue", "operating_cost", "net_profit"]
    list_filter = ["report_type", "year"]
    readonly_fields = ["created_at", "updated_at"]
