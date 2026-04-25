"""Admin configuration for marketing app."""
from django.contrib import admin

from .models import Campaign, Coupon, Notification


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ["name", "campaign_type", "status", "start_time", "end_time", "actual_reach", "conversion_count"]
    list_filter = ["campaign_type", "status"]
    search_fields = ["name", "description"]
    readonly_fields = ["created_at", "updated_at"]
    date_hierarchy = "start_time"


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ["code", "discount_type", "discount_value", "status", "used_quantity", "valid_until"]
    list_filter = ["discount_type", "status", "campaign"]
    search_fields = ["code"]
    readonly_fields = ["code", "issued_quantity", "used_quantity", "created_at"]


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ["title", "channel", "status", "scheduled_at", "sent_at", "recipient_count"]
    list_filter = ["channel", "status"]
    search_fields = ["title", "content"]
    readonly_fields = ["sent_at", "recipient_count", "created_at"]
