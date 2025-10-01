from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse
from django.urls import include, path
from django.views.decorators.cache import never_cache
from django.views.decorators.clickjacking import xframe_options_exempt
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.gzip import gzip_page
from django.views.decorators.http import require_http_methods

from secret_guest_api.analytics.booking_analytics import booking_analytics_view
from secret_guest_api.analytics.excel_export import hotel_analytics_export_excel
from secret_guest_api.analytics.hotel_analytics import (
    hotel_analytics_export_json,
    hotel_analytics_view,
)
from secret_guest_api.analytics.users_analytics import users_analytics_view
from secret_guest_api.views import admin_index, simple_analytics_view

from .csrf import csrf_token_view


@csrf_exempt
@never_cache
@xframe_options_exempt
@gzip_page
@require_http_methods(["GET"])
def simple_health(request):
    """Simple health check that bypasses all middleware"""
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin_index, name="admin_index"),
    path(
        "admin/analytics/",
        simple_analytics_view,
        name="analytics",
    ),
    path(
        "admin/analytics/bookings/",
        booking_analytics_view,
        name="analytics_bookings",
    ),
    path(
        "admin/analytics/hotels/",
        hotel_analytics_view,
        name="analytics_hotels",
    ),
    path(
        "admin/analytics/hotels/export/",
        hotel_analytics_export_json,
        name="analytics_hotels_export",
    ),
    path(
        "admin/analytics/hotels/export/excel/",
        hotel_analytics_export_excel,
        name="analytics_hotels_export_excel",
    ),
    path(
        "admin/analytics/users/",
        users_analytics_view,
        name="analytics_users",
    ),
    path("api/", include("secret_guest_api.urls")),
    path("health/", simple_health),
    path("csrf-token/", csrf_token_view, name="csrf_token"),
]

# Serve static files in development
if settings.DEBUG:
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.STATIC_ROOT,
    )
