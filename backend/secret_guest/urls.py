from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('secret_guest_api.urls')),
    path('health/', lambda request: JsonResponse({'status': 'ok'})),
]

from django.http import JsonResponse
