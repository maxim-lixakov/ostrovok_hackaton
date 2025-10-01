"""
Hotel analytics view for comprehensive hotel performance analysis.
"""

import json

from django.db import connection
from django.http import HttpResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
@never_cache
def hotel_analytics_view(request):
    """Comprehensive hotel analytics with filtering and charts."""
    # Get filter parameters
    country_id = request.GET.get("country_id")
    city_id = request.GET.get("city_id")
    hotel_id = request.GET.get("hotel_id")

    # Get countries for filter
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT id, name FROM country ORDER BY name"
        )
        countries = cursor.fetchall()

        # Get cities for selected country
        cities = []
        if country_id:
            cursor.execute(
                "SELECT id, name FROM city WHERE country_id = %s "
                "ORDER BY name",
                [country_id],
            )
            cities = cursor.fetchall()

        # Get hotels for selected city
        hotels = []
        if city_id:
            cursor.execute(
                "SELECT id, name FROM hotel WHERE city_id = %s ORDER BY name",
                [city_id],
            )
            hotels = cursor.fetchall()

        # Get criteria data for selected hotel
        criteria_data = []
        if hotel_id:
            cursor.execute(
                """
                SELECT
                    c.id,
                    c.name,
                    c.description,
                    AVG(ca.rate) as avg_rating,
                    COUNT(ca.id) as answer_count,
                    STRING_AGG(DISTINCT ca.comment, ' | ') as comments
                FROM criterion c
                LEFT JOIN criterion_answer ca ON c.id = ca.criterion_id
                LEFT JOIN visit v ON ca.visit_id = v.id
                LEFT JOIN booking b ON v.booking_id = b.id
                WHERE b.hotel_id = %s
                GROUP BY c.id, c.name, c.description
                ORDER BY c.name
            """,
                [hotel_id],
            )
            criteria_data = cursor.fetchall()

    # Build HTML response
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Hotel Analytics Dashboard</title>
        <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .header {{
                background: #007cba;
                color: white;
                padding: 20px;
                margin: -40px -40px 20px -40px;
            }}
            .filters {{
                background: #f8f9fa;
                padding: 20px;
                border-radius: 5px;
                margin: 20px 0;
            }}
            .filter-group {{
                margin: 10px 0;
            }}
            .filter-group label {{
                display: inline-block;
                width: 100px;
                font-weight: bold;
            }}
            .filter-group select {{
                width: 200px;
                padding: 5px;
            }}
            .chart-container {{
                margin: 20px 0;
                background: white;
                padding: 20px;
                border-radius: 5px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            .criteria-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 20px;
                margin: 20px 0;
            }}
            .criteria-card {{
                background: white;
                padding: 15px;
                border-radius: 5px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            }}
            .back-link {{ margin: 20px 0; }}
            .back-link a {{ color: #007cba; text-decoration: none; }}
            .back-link a:hover {{ text-decoration: underline; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🏨 Аналитика отелей</h1>
            <p>Комплексный анализ производительности отелей по критериям</p>
        </div>

        <div class="filters">
            <h3>Фильтры</h3>
            <form method="GET">
                <div class="filter-group">
                    <label for="country_id">Страна:</label>
                    <select name="country_id" id="country_id"
                            onchange="this.form.submit()">
                        <option value="">Выберите страну</option>
                        {''.join([
                            '<option value="{}" {}>{}</option>'.format(
                                c[0],
                                'selected' if str(c[0]) == str(country_id)
                                else '',
                                c[1]
                            ) for c in countries
                        ])}
                    </select>
                </div>
                <div class="filter-group">
                    <label for="city_id">Город:</label>
                    <select name="city_id" id="city_id"
                            onchange="this.form.submit()">
                        <option value="">Выберите город</option>
                        {''.join([
                            '<option value="{}" {}>{}</option>'.format(
                                c[0],
                                'selected' if str(c[0]) == str(city_id)
                                else '',
                                c[1]
                            ) for c in cities
                        ])}
                    </select>
                </div>
                <div class="filter-group">
                    <label for="hotel_id">Отель:</label>
                    <select name="hotel_id" id="hotel_id"
                            onchange="this.form.submit()">
                        <option value="">Выберите отель</option>
                        {''.join([
                            '<option value="{}" {}>{}</option>'.format(
                                h[0],
                                'selected' if str(h[0]) == str(hotel_id)
                                else '',
                                h[1]
                            ) for h in hotels
                        ])}
                    </select>
                </div>
            </form>
        </div>

        <div class="back-link">
            <a href="/admin/">← Назад к панели администратора</a>
        </div>
    """

    if criteria_data:
        html += """
        <div class="chart-container">
            <h3>Обзор производительности по критериям</h3>
            <canvas id="criteriaChart" width="400" height="200"></canvas>
        </div>

        <div class="criteria-grid">
        """

        for criterion in criteria_data:
            (
                criterion_id,
                name,
                description,
                avg_rating,
                answer_count,
                comments,
            ) = criterion
            avg_rating = (
                float(avg_rating) if avg_rating else 0
            )
            html += f"""
            <div class="criteria-card">
                <h4>{name}</h4>
                <p><strong>Средняя оценка:</strong> {avg_rating:.1f}/5</p>
                <p><strong>Ответов:</strong> {answer_count}</p>
                <p><strong>Описание:</strong> {description}</p>
                {f'<p><strong>Комментарии:</strong> {comments[:200]}...</p>'
                 if comments else ''}
            </div>
            """

        html += "</div>"

        # Add Chart.js script
        html += (
            """
        <script>
            const ctx = document.getElementById('criteriaChart')
                .getContext('2d');
            const criteriaData = """
            + json.dumps(
                [
                    {
                        "name": c[1],
                        "rating": (
                            float(c[3]) if c[3] else 0
                        ),
                        "count": c[4],
                    }
                    for c in criteria_data
                ]
            )
            + """;

            new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: criteriaData.map(c => c.name),
                    datasets: [{
                        label: 'Средняя оценка',
                        data: criteriaData.map(c => c.rating),
                        backgroundColor: 'rgba(54, 162, 235, 0.2)',
                        borderColor: 'rgba(54, 162, 235, 1)',
                        borderWidth: 1
                    }]
                },
                options: {
                    responsive: true,
                    scales: {
                        y: {
                            beginAtZero: true,
                            max: 5
                        }
                    }
                }
            });
        </script>
        """
        )

    html += """
    </body>
    </html>
    """

    return HttpResponse(html)
