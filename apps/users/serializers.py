"""Serializers for users app."""
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from .models import MembershipOrder, PointTransaction, User


class UserRegistrationSerializer(serializers.ModelSerializer):
    """Serializer for user registration."""

    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "phone", "password", "password_confirm"]

    def validate(self, attrs):
        if attrs["password"] != attrs.pop("password_confirm"):
            raise serializers.ValidationError({"password_confirm": "两次密码不一致"})
        return attrs

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserProfileSerializer(serializers.ModelSerializer):
    """Serializer for reading/updating user profile."""

    is_vip = serializers.ReadOnlyField()

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "phone",
            "avatar",
            "membership_level",
            "membership_expiry",
            "points",
            "bio",
            "is_vip",
            "created_at",
        ]
        read_only_fields = ["id", "membership_level", "membership_expiry", "points", "created_at"]


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Custom JWT token serializer that includes user info."""

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token["username"] = user.username
        token["membership_level"] = user.membership_level
        return token


class MembershipOrderSerializer(serializers.ModelSerializer):
    """Serializer for membership orders."""

    class Meta:
        model = MembershipOrder
        fields = ["id", "membership_level", "duration_days", "amount", "status", "created_at", "paid_at"]
        read_only_fields = ["id", "status", "created_at", "paid_at"]


class PointTransactionSerializer(serializers.ModelSerializer):
    """Serializer for point transactions."""

    transaction_type_display = serializers.CharField(source="get_transaction_type_display", read_only=True)

    class Meta:
        model = PointTransaction
        fields = ["id", "transaction_type", "transaction_type_display", "points", "balance", "description", "created_at"]
        read_only_fields = ["id", "created_at"]
