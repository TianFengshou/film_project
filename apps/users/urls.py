"""URL configuration for users app."""
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    CustomTokenObtainPairView,
    MembershipOrderListCreateView,
    PointTransactionListView,
    UserProfileView,
    UserRegistrationView,
)

urlpatterns = [
    # Auth
    path("register/", UserRegistrationView.as_view(), name="user-register"),
    path("login/", CustomTokenObtainPairView.as_view(), name="user-login"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),

    # Profile
    path("profile/", UserProfileView.as_view(), name="user-profile"),

    # Membership
    path("membership/orders/", MembershipOrderListCreateView.as_view(), name="membership-orders"),
    path("points/", PointTransactionListView.as_view(), name="point-transactions"),
]
