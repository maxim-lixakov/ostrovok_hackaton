"""
Users analytics view for comprehensive user behavior analysis.
"""

import json

from django.db import connection
from django.http import HttpResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
@never_cache
def users_analytics_view(request):
    """Comprehensive users analytics with booking distributions."""

    try:
        # Get user statistics
        with connection.cursor() as cursor:
            # Total users count
            cursor.execute('SELECT COUNT(*) FROM "user"')
            total_users = cursor.fetchone()[0]

            # Users with bookings distribution
            cursor.execute(
                """
                SELECT
                    u.id,
                    u.first_name,
                    u.last_name,
                    u.email,
                    COUNT(b.id) as booking_count
                FROM "user" u
                LEFT JOIN booking b ON u.id = b.user_id
                GROUP BY u.id, u.first_name, u.last_name, u.email
                ORDER BY booking_count DESC
            """
            )
            users_with_bookings = cursor.fetchall()

            # Users with pending bookings
            cursor.execute(
                """
                SELECT
                    u.id,
                    u.first_name,
                    u.last_name,
                    u.email,
                    COUNT(b.id) as pending_count
                FROM "user" u
                LEFT JOIN booking b ON u.id = b.user_id
                AND b.status = 'pending'
                GROUP BY u.id, u.first_name, u.last_name, u.email
                HAVING COUNT(b.id) > 0
                ORDER BY pending_count DESC
            """
            )
            users_with_pending = cursor.fetchall()

            # Booking status distribution
            cursor.execute(
                """
                SELECT
                    b.status,
                    COUNT(*) as count
                FROM booking b
                GROUP BY b.status
                ORDER BY count DESC
            """
            )
            booking_status_distribution = cursor.fetchall()

        # Build HTML response
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Аналитика пользователей - Ostrovok Secret Guest</title>
            <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                .header {{
                    background: #007cba;
                    color: white;
                    padding: 20px;
                    margin: -40px -40px 20px -40px;
                }}
                .stats-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit,
                        minmax(250px, 1fr));
                    gap: 20px;
                    margin: 20px 0;
                }}
                .stat-card {{
                    background: white;
                    padding: 20px;
                    border-radius: 5px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                    text-align: center;
                }}
                .stat-card h3 {{
                    margin: 0 0 10px 0;
                    color: #007cba;
                }}
                .stat-card .number {{
                    font-size: 32px;
                    font-weight: bold;
                    color: #333;
                }}
                .chart-container {{
                    margin: 20px 0;
                    background: white;
                    padding: 20px;
                    border-radius: 5px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                }}
                .users-table {{
                    margin: 20px 0;
                    background: white;
                    border-radius: 5px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                    overflow: hidden;
                }}
                .users-table table {{
                    width: 100%;
                    border-collapse: collapse;
                }}
                .users-table th {{
                    background: #f8f9fa;
                    padding: 15px;
                    text-align: left;
                    font-weight: bold;
                    border-bottom: 1px solid #ddd;
                }}
                .users-table td {{
                    padding: 15px;
                    border-bottom: 1px solid #eee;
                }}
                .users-table tr:hover {{
                    background: #f8f9fa;
                }}
                .back-link {{ margin: 20px 0; }}
                .back-link a {{ color: #007cba; text-decoration: none; }}
                .back-link a:hover {{ text-decoration: underline; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>👥 Аналитика пользователей</h1>
                <p>Анализ поведения пользователей и распределения
                бронирований</p>
            </div>

            <div class="stats-grid">
                <div class="stat-card">
                    <h3>Всего пользователей</h3>
                    <div class="number">{total_users}</div>
                </div>
                <div class="stat-card">
                    <h3>Пользователи с бронированиями</h3>
                    <div class="number">{len([u for u in users_with_bookings
                                              if u[4] > 0])}</div>
                </div>
                <div class="stat-card">
                    <h3>Пользователи с ожидающими бронированиями</h3>
                    <div class="number">{len(users_with_pending)}</div>
                </div>
                <div class="stat-card">
                    <h3>Всего бронирований</h3>
                    <div class="number">{sum(u[4] for u in users_with_bookings)}</div>
                </div>
            </div>

            <div class="back-link">
                <a href="/admin/">← Назад к панели администратора</a>
            </div>

            <div class="chart-container">
                <h3>Статусы бронирований</h3>
                <canvas id="statusChart" width="400" height="200"></canvas>
            </div>

            <div class="users-table">
                <h3 style="padding: 20px; margin: 0; background: #f8f9fa;">
                    Пользователи с бронированиями</h3>
                <table>
                    <thead>
                        <tr>
                            <th>Имя</th>
                            <th>Email</th>
                            <th>Количество бронирований</th>
                        </tr>
                    </thead>
                    <tbody>
        """

        for user in users_with_bookings:
            if user[4] > 0:  # Only show users with bookings
                html += f"""
                        <tr>
                            <td>{user[1]} {user[2]}</td>
                            <td>{user[3]}</td>
                            <td>{user[4]}</td>
                        </tr>
                """

        html += """
                    </tbody>
                </table>
            </div>

            <div class="users-table">
                <h3 style="padding: 20px; margin: 0; background: #f8f9fa;">
                    Пользователи с ожидающими бронированиями</h3>
                <table>
                    <thead>
                        <tr>
                            <th>Имя</th>
                            <th>Email</th>
                            <th>Ожидающих бронирований</th>
                        </tr>
                    </thead>
                    <tbody>
        """

        for user in users_with_pending:
            html += f"""
                        <tr>
                            <td>{user[1]} {user[2]}</td>
                            <td>{user[3]}</td>
                            <td>{user[4]}</td>
                        </tr>
            """

        html += f"""
                    </tbody>
                </table>
            </div>

            <script>
                // Status chart
                const statusCtx = document.getElementById('statusChart')
                    .getContext('2d');
                const statusData = {json.dumps([
                    {'status': s[0], 'count': s[1]}
                    for s in booking_status_distribution
                ])};

                new Chart(statusCtx, {{
                    type: 'bar',
                    data: {{
                        labels: statusData.map(s => s.status),
                        datasets: [{{
                            label: 'Количество',
                            data: statusData.map(s => s.count),
                            backgroundColor: 'rgba(75, 192, 192, 0.8)',
                            borderColor: 'rgba(75, 192, 192, 1)',
                            borderWidth: 1
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        scales: {{
                            y: {{
                                beginAtZero: true
                            }}
                        }}
                    }}
                }});
            </script>
        </body>
        </html>
        """

        return HttpResponse(html)

    except Exception as e:
        return HttpResponse(
            f"<h1>Ошибка</h1><p>Произошла ошибка при загрузке данных: {str(e)}</p>"
        )
