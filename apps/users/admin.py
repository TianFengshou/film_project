"""Admin configuration for users app."""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import MembershipOrder, PointTransaction, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ["username", "email", "phone", "membership_level", "points", "is_active"]
    list_filter = ["membership_level", "is_active", "is_staff"]
    search_fields = ["username", "email", "phone"]
    fieldsets = UserAdmin.fieldsets + (
        (
            "会员信息",
            {
                "fields": (
                    "phone",
                    "avatar",
                    "membership_level",
                    "membership_expiry",
                    "points",
                    "bio",
                )
            },
        ),
    )


@admin.register(MembershipOrder)
class MembershipOrderAdmin(admin.ModelAdmin):
    list_display = ["user", "membership_level", "duration_days", "amount", "status", "created_at"]
    list_filter = ["status", "membership_level"]
    search_fields = ["user__username", "user__email"]
    readonly_fields = ["created_at", "paid_at"]


@admin.register(PointTransaction)
class PointTransactionAdmin(admin.ModelAdmin):
    list_display = ["user", "transaction_type", "points", "balance", "description", "created_at"]
    list_filter = ["transaction_type"]
    search_fields = ["user__username", "description"]
    readonly_fields = ["created_at"]
