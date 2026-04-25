"""Serializers for marketing app."""
from rest_framework import serializers

from .models import Campaign, Coupon, Notification


class CampaignListSerializer(serializers.ModelSerializer):
    campaign_type_display = serializers.CharField(source="get_campaign_type_display", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    is_active = serializers.ReadOnlyField()
    conversion_rate = serializers.ReadOnlyField()

    class Meta:
        model = Campaign
        fields = [
            "id",
            "name",
            "campaign_type",
            "campaign_type_display",
            "status",
            "status_display",
            "start_time",
            "end_time",
            "is_active",
            "actual_reach",
            "conversion_count",
            "conversion_rate",
        ]


class CampaignDetailSerializer(serializers.ModelSerializer):
    campaign_type_display = serializers.CharField(source="get_campaign_type_display", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    is_active = serializers.ReadOnlyField()
    conversion_rate = serializers.ReadOnlyField()

    class Meta:
        model = Campaign
        fields = "__all__"
        read_only_fields = ["id", "created_by", "created_at", "updated_at"]


class CouponSerializer(serializers.ModelSerializer):
    discount_type_display = serializers.CharField(source="get_discount_type_display", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)
    is_valid = serializers.SerializerMethodField()

    class Meta:
        model = Coupon
        fields = [
            "id",
            "campaign",
            "code",
            "discount_type",
            "discount_type_display",
            "discount_value",
            "min_order_amount",
            "max_discount_amount",
            "total_quantity",
            "issued_quantity",
            "used_quantity",
            "status",
            "status_display",
            "valid_from",
            "valid_until",
            "is_valid",
            "created_at",
        ]
        read_only_fields = ["id", "code", "issued_quantity", "used_quantity", "created_at"]

    def get_is_valid(self, obj):
        return obj.is_valid()


class NotificationSerializer(serializers.ModelSerializer):
    channel_display = serializers.CharField(source="get_channel_display", read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Notification
        fields = [
            "id",
            "campaign",
            "channel",
            "channel_display",
            "title",
            "content",
            "status",
            "status_display",
            "scheduled_at",
            "sent_at",
            "recipient_count",
            "created_at",
        ]
        read_only_fields = ["id", "sent_at", "recipient_count", "created_at"]
