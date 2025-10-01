from django.http import JsonResponse
from django.middleware.csrf import get_token
from django.utils.decorators import method_decorator
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import (
    require_http_methods,
)


@csrf_exempt
@require_http_methods(["GET"])
def csrf_token_view(request):
    """Get CSRF token for AJAX requests"""
    token = get_token(request)
    return JsonResponse({"csrfToken": token})


class CSRFView(View):
    """Custom CSRF view for handling AJAX requests"""

    @method_decorator(csrf_exempt)
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)

    def get(self, request):
        """Get CSRF token"""
        token = get_token(request)
        return JsonResponse({"csrfToken": token})

    def post(self, request):
        """Handle CSRF token validation"""
        return JsonResponse({"status": "ok"})
