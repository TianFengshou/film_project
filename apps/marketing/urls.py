"""URL configuration for marketing app."""
from django.urls import path

from .views import (
    CampaignDetailView,
    CampaignListCreateView,
    CouponDetailView,
    CouponListCreateView,
    NotificationDetailView,
    NotificationListCreateView,
)

urlpatterns = [
    path("campaigns/", CampaignListCreateView.as_view(), name="campaign-list"),
    path("campaigns/<int:pk>/", CampaignDetailView.as_view(), name="campaign-detail"),
    path("coupons/", CouponListCreateView.as_view(), name="coupon-list"),
    path("coupons/<int:pk>/", CouponDetailView.as_view(), name="coupon-detail"),
    path("notifications/", NotificationListCreateView.as_view(), name="notification-list"),
    path("notifications/<int:pk>/", NotificationDetailView.as_view(), name="notification-detail"),
]
