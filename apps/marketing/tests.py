"""Tests for marketing app."""
from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.utils import timezone

from apps.users.models import User

from .models import Campaign, Coupon


class CampaignTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="admin", password="adminpass")
        now = timezone.now()
        self.campaign = Campaign.objects.create(
            name="春节活动",
            campaign_type=Campaign.CampaignType.SEASONAL,
            status=Campaign.Status.ACTIVE,
            start_time=now - timedelta(hours=1),
            end_time=now + timedelta(days=7),
            actual_reach=10000,
            conversion_count=500,
            created_by=self.user,
        )

    def test_campaign_str(self):
        self.assertEqual(str(self.campaign), "春节活动")

    def test_is_active(self):
        self.assertTrue(self.campaign.is_active)

    def test_conversion_rate(self):
        self.assertEqual(self.campaign.conversion_rate, 5.0)


class CouponTests(TestCase):
    def setUp(self):
        now = timezone.now()
        self.coupon = Coupon.objects.create(
            discount_type=Coupon.DiscountType.FIXED,
            discount_value=Decimal("20.00"),
            min_order_amount=Decimal("100.00"),
            valid_from=now - timedelta(days=1),
            valid_until=now + timedelta(days=30),
        )

    def test_coupon_is_valid(self):
        self.assertTrue(self.coupon.is_valid())

    def test_coupon_code_generated(self):
        self.assertEqual(len(self.coupon.code), 10)

    def test_expired_coupon_is_invalid(self):
        self.coupon.valid_until = timezone.now() - timedelta(days=1)
        self.coupon.save()
        self.assertFalse(self.coupon.is_valid())
