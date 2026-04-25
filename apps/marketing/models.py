"""Marketing and promotion models."""
import secrets
import string

from django.conf import settings
from django.db import models
from django.utils import timezone


def generate_coupon_code():
    """Generate a cryptographically secure random 10-character coupon code."""
    chars = string.ascii_uppercase + string.digits
    return "".join(secrets.choice(chars) for _ in range(10))


class Campaign(models.Model):
    """Marketing campaign."""

    class CampaignType(models.TextChoices):
        FILM_PROMOTION = "film_promotion", "影视宣推"
        GAME_PROMOTION = "game_promotion", "游戏推广"
        MEMBERSHIP = "membership", "会员促销"
        CROSSOVER = "crossover", "影游联动"
        SEASONAL = "seasonal", "节日活动"

    class Status(models.TextChoices):
        DRAFT = "draft", "草稿"
        SCHEDULED = "scheduled", "已排期"
        ACTIVE = "active", "进行中"
        ENDED = "ended", "已结束"
        CANCELLED = "cancelled", "已取消"

    name = models.CharField("活动名称", max_length=200)
    campaign_type = models.CharField("活动类型", max_length=30, choices=CampaignType.choices)
    status = models.CharField("状态", max_length=20, choices=Status.choices, default=Status.DRAFT)
    description = models.TextField("活动描述", blank=True)
    start_time = models.DateTimeField("开始时间")
    end_time = models.DateTimeField("结束时间")
    budget = models.DecimalField("营销预算（万元）", max_digits=10, decimal_places=2, null=True, blank=True)
    actual_spend = models.DecimalField("实际花费（万元）", max_digits=10, decimal_places=2, null=True, blank=True)
    target_reach = models.PositiveIntegerField("目标触达人数", null=True, blank=True)
    actual_reach = models.PositiveIntegerField("实际触达人数", default=0)
    conversion_count = models.PositiveIntegerField("转化人数", default=0)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name="campaigns",
    )
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "营销活动"
        verbose_name_plural = "营销活动"
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    @property
    def is_active(self):
        now = timezone.now()
        return self.status == self.Status.ACTIVE and self.start_time <= now <= self.end_time

    @property
    def conversion_rate(self):
        if self.actual_reach and self.actual_reach > 0:
            return round(self.conversion_count / self.actual_reach * 100, 2)
        return 0.0


class Coupon(models.Model):
    """Discount coupon."""

    class DiscountType(models.TextChoices):
        FIXED = "fixed", "固定金额"
        PERCENTAGE = "percentage", "折扣百分比"

    class CouponStatus(models.TextChoices):
        ACTIVE = "active", "有效"
        USED = "used", "已使用"
        EXPIRED = "expired", "已过期"
        DISABLED = "disabled", "已禁用"

    campaign = models.ForeignKey(Campaign, on_delete=models.SET_NULL, null=True, blank=True, related_name="coupons")
    code = models.CharField("券码", max_length=20, unique=True, default=generate_coupon_code)
    discount_type = models.CharField("优惠类型", max_length=20, choices=DiscountType.choices)
    discount_value = models.DecimalField("优惠金额/折扣", max_digits=8, decimal_places=2)
    min_order_amount = models.DecimalField("最低消费金额", max_digits=10, decimal_places=2, default=0)
    max_discount_amount = models.DecimalField(
        "最大优惠金额", max_digits=10, decimal_places=2, null=True, blank=True
    )
    total_quantity = models.PositiveIntegerField("发行总量", null=True, blank=True)
    issued_quantity = models.PositiveIntegerField("已发行数量", default=0)
    used_quantity = models.PositiveIntegerField("已使用数量", default=0)
    status = models.CharField("状态", max_length=20, choices=CouponStatus.choices, default=CouponStatus.ACTIVE)
    valid_from = models.DateTimeField("有效期开始")
    valid_until = models.DateTimeField("有效期结束")
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "优惠券"
        verbose_name_plural = "优惠券"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.code} ({self.get_discount_type_display()})"

    def is_valid(self):
        now = timezone.now()
        return (
            self.status == self.CouponStatus.ACTIVE
            and self.valid_from <= now <= self.valid_until
            and (self.total_quantity is None or self.used_quantity < self.total_quantity)
        )


class Notification(models.Model):
    """Push notification / message."""

    class Channel(models.TextChoices):
        IN_APP = "in_app", "站内消息"
        PUSH = "push", "App Push"
        SMS = "sms", "短信"
        EMAIL = "email", "邮件"

    class Status(models.TextChoices):
        DRAFT = "draft", "草稿"
        SCHEDULED = "scheduled", "已排期"
        SENT = "sent", "已发送"
        FAILED = "failed", "发送失败"

    campaign = models.ForeignKey(Campaign, on_delete=models.SET_NULL, null=True, blank=True, related_name="notifications")
    channel = models.CharField("推送渠道", max_length=20, choices=Channel.choices)
    title = models.CharField("标题", max_length=200)
    content = models.TextField("内容")
    status = models.CharField("状态", max_length=20, choices=Status.choices, default=Status.DRAFT)
    scheduled_at = models.DateTimeField("计划发送时间", null=True, blank=True)
    sent_at = models.DateTimeField("实际发送时间", null=True, blank=True)
    recipient_count = models.PositiveIntegerField("发送人数", default=0)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "推送通知"
        verbose_name_plural = "推送通知"
        ordering = ["-created_at"]

    def __str__(self):
        return f"[{self.get_channel_display()}] {self.title}"
