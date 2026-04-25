"""User and membership models."""
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Extended user model with membership and profile information."""

    class MembershipLevel(models.TextChoices):
        REGULAR = "regular", "普通会员"
        PREMIUM = "premium", "高级会员"
        VIP = "vip", "VIP 会员"

    phone = models.CharField("手机号", max_length=20, blank=True)
    avatar = models.ImageField("头像", upload_to="avatars/", blank=True)
    membership_level = models.CharField(
        "会员等级",
        max_length=20,
        choices=MembershipLevel.choices,
        default=MembershipLevel.REGULAR,
    )
    membership_expiry = models.DateTimeField("会员到期时间", null=True, blank=True)
    points = models.PositiveIntegerField("积分", default=0)
    bio = models.TextField("个人简介", blank=True)
    created_at = models.DateTimeField("注册时间", auto_now_add=True)
    updated_at = models.DateTimeField("更新时间", auto_now=True)

    class Meta:
        verbose_name = "用户"
        verbose_name_plural = "用户"
        ordering = ["-created_at"]

    def __str__(self):
        return self.username

    @property
    def is_vip(self):
        """Check if the user is a VIP member."""
        from django.utils import timezone

        return (
            self.membership_level == self.MembershipLevel.VIP
            and self.membership_expiry is not None
            and self.membership_expiry > timezone.now()
        )


class MembershipOrder(models.Model):
    """Membership purchase order."""

    class Status(models.TextChoices):
        PENDING = "pending", "待支付"
        PAID = "paid", "已支付"
        CANCELLED = "cancelled", "已取消"
        REFUNDED = "refunded", "已退款"

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="membership_orders")
    membership_level = models.CharField("会员等级", max_length=20, choices=User.MembershipLevel.choices)
    duration_days = models.PositiveIntegerField("购买天数")
    amount = models.DecimalField("金额", max_digits=10, decimal_places=2)
    status = models.CharField("状态", max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)
    paid_at = models.DateTimeField("支付时间", null=True, blank=True)

    class Meta:
        verbose_name = "会员订单"
        verbose_name_plural = "会员订单"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} - {self.get_membership_level_display()} - {self.amount}"


class PointTransaction(models.Model):
    """User point transaction record."""

    class TransactionType(models.TextChoices):
        EARN = "earn", "获得"
        REDEEM = "redeem", "兑换"
        EXPIRE = "expire", "过期"

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="point_transactions")
    transaction_type = models.CharField("类型", max_length=20, choices=TransactionType.choices)
    points = models.IntegerField("积分变动")
    balance = models.PositiveIntegerField("变动后余额")
    description = models.CharField("描述", max_length=255)
    created_at = models.DateTimeField("创建时间", auto_now_add=True)

    class Meta:
        verbose_name = "积分记录"
        verbose_name_plural = "积分记录"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user} {self.get_transaction_type_display()} {self.points}"
