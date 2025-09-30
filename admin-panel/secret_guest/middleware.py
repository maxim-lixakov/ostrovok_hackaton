from django.http import JsonResponse


class HealthCheckMiddleware:
    """
    Middleware to handle health checks before any other processing
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Handle health check before any other processing
        if request.path == "/health/":
            return JsonResponse({"status": "ok"})

        response = self.get_response(request)
        return response
