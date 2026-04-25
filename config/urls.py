"""Root URL configuration."""
from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

urlpatterns = [
    # Admin
    path("admin/", admin.site.urls),

    # API v1
    path("api/v1/users/", include("apps.users.urls")),
    path("api/v1/films/", include("apps.films.urls")),
    path("api/v1/games/", include("apps.games.urls")),
    path("api/v1/analytics/", include("apps.analytics.urls")),
    path("api/v1/marketing/", include("apps.marketing.urls")),

    # API Documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),
]
