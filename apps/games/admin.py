"""Admin configuration for games app."""
from django.contrib import admin

from .models import CensorshipRecord, Game, GameActivity, GameVersion


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ["name", "genre", "platform", "status", "developer", "launch_date"]
    list_filter = ["genre", "platform", "status"]
    search_fields = ["name", "name_en", "developer", "publisher"]
    date_hierarchy = "launch_date"
    readonly_fields = ["created_at", "updated_at"]


@admin.register(GameVersion)
class GameVersionAdmin(admin.ModelAdmin):
    list_display = ["game", "version_number", "released_at", "created_at"]
    search_fields = ["game__name", "version_number"]
    readonly_fields = ["created_at"]


@admin.register(GameActivity)
class GameActivityAdmin(admin.ModelAdmin):
    list_display = ["game", "name", "activity_type", "start_time", "end_time", "is_active"]
    list_filter = ["activity_type", "is_active"]
    search_fields = ["game__name", "name"]


@admin.register(CensorshipRecord)
class CensorshipRecordAdmin(admin.ModelAdmin):
    list_display = ["game", "record_type", "status", "authority", "submission_date", "approval_date"]
    list_filter = ["record_type", "status"]
    search_fields = ["game__name", "approval_number"]
    readonly_fields = ["created_at"]
