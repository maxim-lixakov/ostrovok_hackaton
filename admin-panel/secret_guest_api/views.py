"""
Custom views for the admin panel.
"""
from django.contrib import admin
from django.http import HttpResponse
from django.shortcuts import render
from django.views.decorators.cache import never_cache


class FakeUser:
    """Fake user object that bypasses all authentication checks."""
    is_superuser = True
    is_active = True
    is_staff = True
    id = 1
    username = 'admin'
    email = 'admin@example.com'
    
    def has_module_perms(self, app_label):
        return True
    
    def has_perm(self, perm, obj=None):
        return True
    
    def __getattr__(self, name):
        return True


@never_cache
def admin_index(request):
    """Simple admin index that bypasses authentication."""
    # Set fake user
    request.user = FakeUser()
    
    # Simple HTML response
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Django Administration</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .header { background: #417690; color: white; padding: 20px; margin: -40px -40px 20px -40px; }
            .content { margin: 20px 0; }
            .model { margin: 10px 0; padding: 10px; border: 1px solid #ddd; }
            .model a { text-decoration: none; color: #417690; font-weight: bold; }
            .model a:hover { text-decoration: underline; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Django Administration</h1>
            <p>Welcome to the admin panel. Authentication has been disabled.</p>
        </div>
        <div class="content">
            <h2>Available Models:</h2>
            <div class="model">
                <a href="/admin/analytics/">📊 Analytics Dashboard</a>
                <p>View analytics and reports</p>
            </div>
            <div class="model">
                <a href="/admin/analytics/bookings/">📅 Booking Analytics</a>
                <p>Booking statistics and trends</p>
            </div>
            <div class="model">
                <a href="/admin/analytics/hotels/">🏨 Hotel Analytics</a>
                <p>Hotel performance metrics</p>
            </div>
            <div class="model">
                <a href="/admin/analytics/users/">👥 User Analytics</a>
                <p>User behavior and statistics</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return HttpResponse(html)
