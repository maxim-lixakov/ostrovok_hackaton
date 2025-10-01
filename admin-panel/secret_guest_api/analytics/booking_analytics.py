"""
Booking analytics view for comprehensive booking analysis with time distributions.
"""

import json

from django.db import connection
from django.http import HttpResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
@never_cache
def booking_analytics_view(request):
    """Comprehensive booking analytics with time-based distributions."""

    try:
        # Get booking statistics
        with connection.cursor() as cursor:
            # Total bookings count
            cursor.execute("SELECT COUNT(*) FROM booking")
            total_bookings = cursor.fetchone()[0]

            # Bookings by status
            cursor.execute(
                """
                SELECT
                    status,
                    COUNT(*) as count
                FROM booking
                GROUP BY status
                ORDER BY count DESC
            """
            )
            bookings_by_status = cursor.fetchall()

            # Daily bookings distribution (last 30 days)
            cursor.execute(
                """
                SELECT
                    DATE(created_at) as booking_date,
                    COUNT(*) as daily_count
                FROM booking
                WHERE created_at >= CURRENT_DATE - INTERVAL '30 days'
                GROUP BY DATE(created_at)
                ORDER BY booking_date
            """
            )
            daily_bookings = cursor.fetchall()

            # Weekly bookings distribution (last 12 weeks)
            cursor.execute(
                """
                SELECT
                    DATE_TRUNC('week', created_at) as week_start,
                    COUNT(*) as weekly_count
                FROM booking
                WHERE created_at >= CURRENT_DATE - INTERVAL '12 weeks'
                GROUP BY DATE_TRUNC('week', created_at)
                ORDER BY week_start
            """
            )
            weekly_bookings = cursor.fetchall()

            # Monthly bookings distribution (last 12 months)
            cursor.execute(
                """
                SELECT
                    DATE_TRUNC('month', created_at) as month_start,
                    COUNT(*) as monthly_count
                FROM booking
                WHERE created_at >= CURRENT_DATE - INTERVAL '12 months'
                GROUP BY DATE_TRUNC('month', created_at)
                ORDER BY month_start
            """
            )
            monthly_bookings = cursor.fetchall()

        # Calculate status counts
        confirmed_count = sum(1 for b in bookings_by_status if b[0] == "confirmed")
        pending_count = sum(1 for b in bookings_by_status if b[0] == "pending")
        cancelled_count = sum(1 for b in bookings_by_status if b[0] == "cancelled")

        # Bookings by hotel
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    h.name as hotel_name,
                    COUNT(b.id) as booking_count
                FROM booking b
                JOIN hotel h ON b.hotel_id = h.id
                GROUP BY h.name
                ORDER BY booking_count DESC
                LIMIT 10
            """
            )
            bookings_by_hotel = cursor.fetchall()

            # Bookings by user
            cursor.execute(
                """
                SELECT
                    u.first_name,
                    u.last_name,
                    u.email,
                    COUNT(b.id) as booking_count
                FROM booking b
                JOIN "user" u ON b.user_id = u.id
                GROUP BY u.id, u.first_name, u.last_name, u.email
                ORDER BY booking_count DESC
                LIMIT 10
            """
            )
            bookings_by_user = cursor.fetchall()

            # Recent bookings
            cursor.execute(
                """
                SELECT
                    b.id,
                    b.status,
                    b.created_at,
                    u.first_name,
                    u.last_name,
                    h.name as hotel_name
                FROM booking b
                JOIN "user" u ON b.user_id = u.id
                JOIN hotel h ON b.hotel_id = h.id
                ORDER BY b.created_at DESC
                LIMIT 20
            """
            )
            recent_bookings = cursor.fetchall()

        # Build HTML response
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Аналитика бронирований - Ostrovok Secret Guest</title>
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
                    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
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
                .charts-grid {{
                    display: grid;
                    grid-template-columns: 1fr 1fr;
                    gap: 20px;
                    margin: 20px 0;
                }}
                .chart-container {{
                    background: white;
                    padding: 20px;
                    border-radius: 5px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                }}
                .bookings-table {{
                    margin: 20px 0;
                    background: white;
                    border-radius: 5px;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                    overflow: hidden;
                }}
                .bookings-table table {{
                    width: 100%;
                    border-collapse: collapse;
                }}
                .bookings-table th {{
                    background: #f8f9fa;
                    padding: 15px;
                    text-align: left;
                    font-weight: bold;
                    border-bottom: 1px solid #ddd;
                }}
                .bookings-table td {{
                    padding: 15px;
                    border-bottom: 1px solid #eee;
                }}
                .bookings-table tr:hover {{
                    background: #f8f9fa;
                }}
                .back-link {{ margin: 20px 0; }}
                .back-link a {{ color: #007cba; text-decoration: none; }}
                .back-link a:hover {{ text-decoration: underline; }}
                .status-pending {{ color: #ff9800; font-weight: bold; }}
                .status-confirmed {{ color: #4caf50; font-weight: bold; }}
                .status-cancelled {{ color: #f44336; font-weight: bold; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>📅 Аналитика бронирований</h1>
                <p>Анализ бронирований и временных распределений</p>
            </div>

            <div class="stats-grid">
                <div class="stat-card">
                    <h3>Всего бронирований</h3>
                    <div class="number">{total_bookings}</div>
                </div>
                <div class="stat-card">
                    <h3>Подтвержденных</h3>
                    <div class="number">{confirmed_count}</div>
                </div>
                <div class="stat-card">
                    <h3>Ожидающих</h3>
                    <div class="number">{pending_count}</div>
                </div>
                <div class="stat-card">
                    <h3>Отмененных</h3>
                    <div class="number">{cancelled_count}</div>
                </div>
            </div>

            <div class="back-link">
                <a href="/admin/">← Назад к панели администратора</a>
            </div>

            <div class="charts-grid">
                <div class="chart-container">
                    <h3>Распределение по статусам</h3>
                    <canvas id="statusChart" width="300" height="150"></canvas>
                </div>

                <div class="chart-container">
                    <h3>Бронирования по дням (последние 30 дней)</h3>
                    <canvas id="dailyChart" width="300" height="150"></canvas>
                </div>
            </div>

            <div class="charts-grid">
                <div class="chart-container">
                    <h3>Бронирования по неделям (последние 12 недель)</h3>
                    <canvas id="weeklyChart" width="300" height="150"></canvas>
                </div>

                <div class="chart-container">
                    <h3>Бронирования по месяцам (последние 12 месяцев)</h3>
                    <canvas id="monthlyChart" width="300" height="150"></canvas>
                </div>
            </div>

            <div class="bookings-table">
                <h3 style="padding: 20px; margin: 0; background: #f8f9fa;">
                    Топ отелей по бронированиям</h3>
                <table>
                    <thead>
                        <tr>
                            <th>Отель</th>
                            <th>Количество бронирований</th>
                        </tr>
                    </thead>
                    <tbody>
        """

        for hotel in bookings_by_hotel:
            html += f"""
                        <tr>
                            <td>{hotel[0]}</td>
                            <td>{hotel[1]}</td>
                        </tr>
            """

        html += """
                    </tbody>
                </table>
            </div>

            <div class="bookings-table">
                <h3 style="padding: 20px; margin: 0; background: #f8f9fa;">
                    Топ пользователей по бронированиям</h3>
                <table>
                    <thead>
                        <tr>
                            <th>Пользователь</th>
                            <th>Email</th>
                            <th>Количество бронирований</th>
                        </tr>
                    </thead>
                    <tbody>
        """

        for user in bookings_by_user:
            html += f"""
                        <tr>
                            <td>{user[0]} {user[1]}</td>
                            <td>{user[2]}</td>
                            <td>{user[3]}</td>
                        </tr>
            """

        html += """
                    </tbody>
                </table>
            </div>

            <div class="bookings-table">
                <h3 style="padding: 20px; margin: 0; background: #f8f9fa;">
                    Последние бронирования</h3>
                <table>
                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Статус</th>
                            <th>Дата создания</th>
                            <th>Пользователь</th>
                            <th>Отель</th>
                        </tr>
                    </thead>
                    <tbody>
        """

        for booking in recent_bookings:
            status_class = f"status-{booking[1]}"
            booking_date = (
                booking[2].strftime("%Y-%m-%d %H:%M") if booking[2] else "N/A"
            )
            html += f"""
                        <tr>
                            <td>{booking[0]}</td>
                            <td class="{status_class}">{booking[1]}</td>
                            <td>{booking_date}</td>
                            <td>{booking[3]} {booking[4]}</td>
                            <td>{booking[5]}</td>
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
                    for s in bookings_by_status
                ])};

                new Chart(statusCtx, {{
                    type: 'doughnut',
                    data: {{
                        labels: statusData.map(s => s.status),
                        datasets: [{{
                            data: statusData.map(s => s.count),
                            backgroundColor: [
                                'rgba(76, 175, 80, 0.8)',
                                'rgba(255, 152, 0, 0.8)',
                                'rgba(244, 67, 54, 0.8)',
                                'rgba(33, 150, 243, 0.8)'
                            ],
                            borderWidth: 2
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        plugins: {{
                            legend: {{
                                position: 'bottom'
                            }}
                        }}
                    }}
                }});

                // Daily chart
                const dailyCtx = document.getElementById('dailyChart')
                    .getContext('2d');
                const dailyData = {json.dumps([
                    {'date': str(d[0]), 'count': d[1]}
                    for d in daily_bookings
                ])};

                new Chart(dailyCtx, {{
                    type: 'line',
                    data: {{
                        labels: dailyData.map(d => d.date),
                        datasets: [{{
                            label: 'Бронирования',
                            data: dailyData.map(d => d.count),
                            borderColor: 'rgba(33, 150, 243, 1)',
                            backgroundColor: 'rgba(33, 150, 243, 0.1)',
                            tension: 0.1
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

                // Weekly chart
                const weeklyCtx = document.getElementById('weeklyChart')
                    .getContext('2d');
                const weeklyData = {json.dumps([
                    {'week': str(w[0]), 'count': w[1]}
                    for w in weekly_bookings
                ])};

                new Chart(weeklyCtx, {{
                    type: 'bar',
                    data: {{
                        labels: weeklyData.map(w => w.week),
                        datasets: [{{
                            label: 'Бронирования',
                            data: weeklyData.map(w => w.count),
                            backgroundColor: 'rgba(76, 175, 80, 0.8)',
                            borderColor: 'rgba(76, 175, 80, 1)',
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

                // Monthly chart
                const monthlyCtx = document.getElementById('monthlyChart')
                    .getContext('2d');
                const monthlyData = {json.dumps([
                    {'month': str(m[0]), 'count': m[1]}
                    for m in monthly_bookings
                ])};

                new Chart(monthlyCtx, {{
                    type: 'bar',
                    data: {{
                        labels: monthlyData.map(m => m.month),
                        datasets: [{{
                            label: 'Бронирования',
                            data: monthlyData.map(m => m.count),
                            backgroundColor: 'rgba(255, 152, 0, 0.8)',
                            borderColor: 'rgba(255, 152, 0, 1)',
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
