"""Admin configuration for films app."""
from django.contrib import admin

from .models import Copyright, Film, FilmScript, Genre


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ["name", "name_en"]
    search_fields = ["name", "name_en"]


@admin.register(Film)
class FilmAdmin(admin.ModelAdmin):
    list_display = ["title", "film_type", "status", "director", "release_date", "rating", "box_office"]
    list_filter = ["film_type", "status", "genres"]
    search_fields = ["title", "title_en", "director", "cast"]
    filter_horizontal = ["genres"]
    date_hierarchy = "release_date"
    readonly_fields = ["created_at", "updated_at"]


@admin.register(FilmScript)
class FilmScriptAdmin(admin.ModelAdmin):
    list_display = ["film", "version", "author", "review_status", "created_at"]
    list_filter = ["review_status"]
    search_fields = ["film__title", "author"]
    readonly_fields = ["created_at"]


@admin.register(Copyright)
class CopyrightAdmin(admin.ModelAdmin):
    list_display = ["film", "license_type", "rights_holder", "license_start", "license_end", "territory"]
    list_filter = ["license_type"]
    search_fields = ["film__title", "rights_holder"]
    readonly_fields = ["created_at"]
