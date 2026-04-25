"""Views for users app."""
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import MembershipOrder, PointTransaction, User
from .serializers import (
    CustomTokenObtainPairSerializer,
    MembershipOrderSerializer,
    PointTransactionSerializer,
    UserProfileSerializer,
    UserRegistrationSerializer,
)


class UserRegistrationView(generics.CreateAPIView):
    """Register a new user."""

    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]


class CustomTokenObtainPairView(TokenObtainPairView):
    """JWT login endpoint returning user info with tokens."""

    serializer_class = CustomTokenObtainPairSerializer


class UserProfileView(generics.RetrieveUpdateAPIView):
    """Retrieve or update the authenticated user's profile."""

    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user


class MembershipOrderListCreateView(generics.ListCreateAPIView):
    """List membership orders or create a new one."""

    serializer_class = MembershipOrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return MembershipOrder.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PointTransactionListView(generics.ListAPIView):
    """List point transactions for the authenticated user."""

    serializer_class = PointTransactionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return PointTransaction.objects.filter(user=self.request.user)
