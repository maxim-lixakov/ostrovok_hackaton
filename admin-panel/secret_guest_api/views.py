"""
Custom views for the admin panel.
"""

from django.db import connection
from django.http import HttpResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
@never_cache
def admin_index(request):
    """Simple admin index that bypasses authentication."""
    # Get some data from the database
    with connection.cursor() as cursor:
        cursor.execute('SELECT COUNT(*) FROM "user"')
        user_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM booking")
        booking_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM hotel")
        hotel_count = cursor.fetchone()[0]

    # Simple HTML response
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Django Administration</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .header {{
                background: #417690;
                color: white;
                padding: 20px;
                margin: -40px -40px 20px -40px;
            }}
            .content {{ margin: 20px 0; }}
            .model {{ margin: 10px 0; padding: 10px; border: 1px solid #ddd; }}
            .model a {{ text-decoration: none; color: #417690; font-weight: bold; }}
            .model a:hover {{ text-decoration: underline; }}
            .stats {{ display: flex; gap: 20px; margin: 20px 0; }}
            .stat {{
                background: #f8f9fa;
                padding: 15px;
                border-radius: 5px;
                text-align: center;
            }}
            .stat h3 {{ margin: 0; color: #417690; }}
            .stat p {{ margin: 5px 0 0 0; font-size: 24px; font-weight: bold; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Django Administration</h1>
            <p>Welcome to the admin panel. Authentication has been disabled.</p>
        </div>
        <div class="content">
            <div class="stats">
                <div class="stat">
                    <h3>Users</h3>
                    <p>{user_count}</p>
                </div>
                <div class="stat">
                    <h3>Bookings</h3>
                    <p>{booking_count}</p>
                </div>
                <div class="stat">
                    <h3>Hotels</h3>
                    <p>{hotel_count}</p>
                </div>
            </div>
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


@csrf_exempt
@never_cache
def simple_analytics_view(request):
    """Simple analytics view that bypasses authentication."""
    # Get some data from the database
    with connection.cursor() as cursor:
        cursor.execute('SELECT COUNT(*) FROM "user"')
        user_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM booking")
        booking_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM hotel")
        hotel_count = cursor.fetchone()[0]

    # Simple HTML response
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Analytics Dashboard</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .header {{
                background: #007cba;
                color: white;
                padding: 20px;
                margin: -40px -40px 20px -40px;
            }}
            .content {{ margin: 20px 0; }}
            .stats {{ display: flex; gap: 20px; margin: 20px 0; }}
            .stat {{
                background: #f8f9fa;
                padding: 15px;
                border-radius: 5px;
                text-align: center;
            }}
            .stat h3 {{ margin: 0; color: #007cba; }}
            .stat p {{ margin: 5px 0 0 0; font-size: 24px; font-weight: bold; }}
            .back-link {{ margin: 20px 0; }}
            .back-link a {{ color: #007cba; text-decoration: none; }}
            .back-link a:hover {{ text-decoration: underline; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>📊 Analytics Dashboard</h1>
            <p>Real-time statistics and analytics</p>
        </div>
        <div class="content">
            <div class="stats">
                <div class="stat">
                    <h3>Users</h3>
                    <p>{user_count}</p>
                </div>
                <div class="stat">
                    <h3>Bookings</h3>
                    <p>{booking_count}</p>
                </div>
                <div class="stat">
                    <h3>Hotels</h3>
                    <p>{hotel_count}</p>
                </div>
            </div>
            <div class="back-link">
                <a href="/admin/">← Back to Admin Panel</a>
            </div>
        </div>
    </body>
    </html>
    """

    return HttpResponse(html)
