from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from django.views.decorators.cache import never_cache
from django.views.decorators.clickjacking import xframe_options_exempt
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.gzip import gzip_page
from django.views.decorators.http import require_http_methods
from secret_guest_api.admin import analytics_view


@csrf_exempt
@never_cache
@xframe_options_exempt
@gzip_page
@require_http_methods(["GET"])
def simple_health(request):
    """Simple health check that bypasses all middleware"""
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("admin/analytics/", analytics_view, name="analytics"),
    path("api/", include("secret_guest_api.urls")),
    path("health/", simple_health),
]

# Serve static files in development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
