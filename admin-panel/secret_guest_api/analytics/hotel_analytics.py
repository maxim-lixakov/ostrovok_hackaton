"""
Hotel analytics view for comprehensive hotel performance analysis.
"""

import json

from django.db import connection
from django.http import HttpResponse, JsonResponse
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
        cursor.execute("SELECT id, name FROM country ORDER BY name")
        countries = cursor.fetchall()

        # Get cities for selected country
        cities = []
        if country_id:
            cursor.execute(
                "SELECT id, name FROM city WHERE country_id = %s " "ORDER BY name",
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
            .download-btn {{
                background: #28a745;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 5px;
                cursor: pointer;
                font-size: 14px;
                margin-top: 10px;
            }}
            .download-btn:hover {{
                background: #218838;
            }}
            .download-btn:disabled {{
                background: #6c757d;
                cursor: not-allowed;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>🏨 Аналитика отелей</h1>
            <p>Комплексный анализ производительности отелей по критериям</p>
        </div>

        <div class="filters">
            <h3>Фильтры</h3>
            <form method="GET" id="filterForm">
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
                <div class="filter-group">
                    <button type="button" id="downloadBtn" class="download-btn">
                        📥 Скачать данные (JSON)
                    </button>
                    <button type="button" id="downloadExcelBtn" class="download-btn">
                        📊 Скачать данные (Excel)
                    </button>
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
            avg_rating = float(avg_rating) if avg_rating else 0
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
                        "rating": (float(c[3]) if c[3] else 0),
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

    # Add download functionality JavaScript
    html += """
        <script>
            document.getElementById('downloadBtn').addEventListener(
                'click', function() {{
                const btn = this;
                const originalText = btn.textContent;

                // Disable button and show loading
                btn.disabled = true;
                btn.textContent = '⏳ Загрузка...';

                // Get current filter values
                const form = document.getElementById('filterForm');
                const formData = new FormData(form);
                const params = new URLSearchParams(formData);

                // Create download URL
                const downloadUrl = '/admin/analytics/hotels/export/?' +
                    params.toString();

                // Create temporary link and trigger download
                const link = document.createElement('a');
                link.href = downloadUrl;
                const dateStr = new Date().toISOString().split('T')[0];
                link.download = 'hotels_export_' + dateStr + '.json';
                document.body.appendChild(link);
                link.click();
                document.body.removeChild(link);

                // Re-enable button
                setTimeout(() => {{
                    btn.disabled = false;
                    btn.textContent = originalText;
                }}, 1000);
            }});

            document.getElementById('downloadExcelBtn').addEventListener(
                'click', function() {{
                const btn = this;
                const originalText = btn.textContent;

                // Disable button and show loading
                btn.disabled = true;
                btn.textContent = '⏳ Загрузка...';

                // Get current filter values
                const form = document.getElementById('filterForm');
                const formData = new FormData(form);
                const params = new URLSearchParams(formData);

                // Create download URL
                const downloadUrl = '/admin/analytics/hotels/export/excel/?' +
                    params.toString();

                // Create temporary link and trigger download
                const link = document.createElement('a');
                link.href = downloadUrl;
                const dateStr = new Date().toISOString().split('T')[0];
                link.download = 'hotels_analytics_' + dateStr + '.xlsx';
                document.body.appendChild(link);
                link.click();
                document.body.removeChild(link);

                // Re-enable button
                setTimeout(() => {{
                    btn.disabled = false;
                    btn.textContent = originalText;
                }}, 2000);
            }});
        </script>
    """

    html += """
    </body>
    </html>
    """

    return HttpResponse(html)


@csrf_exempt
@never_cache
def hotel_analytics_export_json(request):
    """Export filtered hotel data as JSON for Ostrovok integration."""
    # Get filter parameters
    country_id = request.GET.get("country_id")
    city_id = request.GET.get("city_id")
    hotel_id = request.GET.get("hotel_id")

    # Build the base query for hotels
    base_query = """
        SELECT
            h.id,
            h.name,
            h.rating,
            h.url,
            c.name as city_name,
            c.id as city_id,
            co.name as country_name,
            co.code as country_code,
            co.id as country_id,
            COUNT(DISTINCT b.id) as booking_count,
            AVG(ca.rate) as avg_criterion_rating,
            COUNT(DISTINCT ca.id) as criterion_answers_count
        FROM hotel h
        LEFT JOIN city c ON h.city_id = c.id
        LEFT JOIN country co ON c.country_id = co.id
        LEFT JOIN booking b ON h.id = b.hotel_id
        LEFT JOIN visit v ON b.id = v.booking_id
        LEFT JOIN criterion_answer ca ON v.id = ca.visit_id
    """

    # Add WHERE conditions based on filters
    where_conditions = []
    params = []

    if country_id:
        where_conditions.append("co.id = %s")
        params.append(country_id)

    if city_id:
        where_conditions.append("c.id = %s")
        params.append(city_id)

    if hotel_id:
        where_conditions.append("h.id = %s")
        params.append(hotel_id)

    # Complete the query
    query = base_query
    if where_conditions:
        query += " WHERE " + " AND ".join(where_conditions)

    query += """
        GROUP BY h.id, h.name, h.rating, h.url, c.name, c.id, co.name, co.code, co.id
        ORDER BY h.name
    """

    # Execute query and fetch results
    with connection.cursor() as cursor:
        cursor.execute(query, params)
        columns = [col[0] for col in cursor.description]
        hotels_data = cursor.fetchall()

        # Get criteria answers for all filtered hotels
        criteria_query = """
            SELECT
                h.id as hotel_id,
                h.name as hotel_name,
                cr.id as criterion_id,
                cr.name as criterion_name,
                cr.description as criterion_description,
                ca.id as answer_id,
                ca.rate,
                ca.comment,
                ca.created_at as answer_created_at,
                v.id as visit_id,
                v.status as visit_status,
                b.id as booking_id,
                b.code as booking_code,
                b.since as booking_since,
                b.until as booking_until,
                u.id as user_id,
                u.first_name,
                u.last_name,
                u.email as user_email,
                cap.id as photo_id,
                cap.s3_url as photo_url
            FROM hotel h
            LEFT JOIN city c ON h.city_id = c.id
            LEFT JOIN country co ON c.country_id = co.id
            LEFT JOIN booking b ON h.id = b.hotel_id
            LEFT JOIN visit v ON b.id = v.booking_id
            LEFT JOIN criterion_answer ca ON v.id = ca.visit_id
            LEFT JOIN criterion cr ON ca.criterion_id = cr.id
            LEFT JOIN "user" u ON b.user_id = u.id
            LEFT JOIN criterion_answer_photo cap ON ca.id = cap.criterion_answer_id
        """

        # Add WHERE conditions for criteria query
        criteria_where_conditions = []
        criteria_params = []

        if country_id:
            criteria_where_conditions.append("co.id = %s")
            criteria_params.append(country_id)

        if city_id:
            criteria_where_conditions.append("c.id = %s")
            criteria_params.append(city_id)

        if hotel_id:
            criteria_where_conditions.append("h.id = %s")
            criteria_params.append(hotel_id)

        # Only get criteria answers (not null)
        criteria_where_conditions.append("ca.id IS NOT NULL")

        if criteria_where_conditions:
            criteria_query += " WHERE " + " AND ".join(criteria_where_conditions)

        criteria_query += " ORDER BY h.id, ca.created_at DESC"

        cursor.execute(criteria_query, criteria_params)
        criteria_columns = [col[0] for col in cursor.description]
        criteria_data = cursor.fetchall()

    # Process criteria data and organize by hotel
    criteria_by_hotel = {}
    for criteria_row in criteria_data:
        criteria_dict = dict(zip(criteria_columns, criteria_row))
        hotel_id = criteria_dict["hotel_id"]

        if hotel_id not in criteria_by_hotel:
            criteria_by_hotel[hotel_id] = []

        # Clean up criteria data
        criteria_answer = {
            "criterion_id": criteria_dict["criterion_id"],
            "criterion_name": criteria_dict["criterion_name"],
            "criterion_description": criteria_dict["criterion_description"],
            "answer_id": criteria_dict["answer_id"],
            "rate": int(criteria_dict["rate"]) if criteria_dict["rate"] else None,
            "comment": criteria_dict["comment"],
            "answer_created_at": (
                criteria_dict["answer_created_at"].isoformat()
                if criteria_dict["answer_created_at"]
                else None
            ),
            "visit_id": criteria_dict["visit_id"],
            "visit_status": criteria_dict["visit_status"],
            "booking_id": criteria_dict["booking_id"],
            "booking_code": criteria_dict["booking_code"],
            "booking_since": (
                criteria_dict["booking_since"].isoformat()
                if criteria_dict["booking_since"]
                else None
            ),
            "booking_until": (
                criteria_dict["booking_until"].isoformat()
                if criteria_dict["booking_until"]
                else None
            ),
            "user_id": criteria_dict["user_id"],
            "user_name": (
                f"{criteria_dict['first_name']} {criteria_dict['last_name']}"
            ).strip(),
            "user_email": criteria_dict["user_email"],
            "photos": [],
        }

        # Add photo if exists
        if criteria_dict["photo_id"] and criteria_dict["photo_url"]:
            criteria_answer["photos"].append(
                {
                    "photo_id": criteria_dict["photo_id"],
                    "s3_url": criteria_dict["photo_url"],
                }
            )

        criteria_by_hotel[hotel_id].append(criteria_answer)

    # Convert to list of dictionaries
    hotels_list = []
    for hotel in hotels_data:
        hotel_dict = dict(zip(columns, hotel))

        # Ensure URL is valid for Ostrovok
        url = hotel_dict.get("url", "")
        if not url.startswith("http"):
            # If URL doesn't start with http, assume it's an Ostrovok path
            url = (
                f"https://ostrovok.ru{url}"
                if url.startswith("/")
                else f"https://ostrovok.ru/{url}"
            )
            hotel_dict["url"] = url

        # Clean up the data for JSON serialization
        hotel_dict["rating"] = (
            float(hotel_dict["rating"]) if hotel_dict["rating"] else None
        )
        hotel_dict["avg_criterion_rating"] = (
            float(hotel_dict["avg_criterion_rating"])
            if hotel_dict["avg_criterion_rating"]
            else None
        )
        hotel_dict["booking_count"] = (
            int(hotel_dict["booking_count"]) if hotel_dict["booking_count"] else 0
        )
        hotel_dict["criterion_answers_count"] = (
            int(hotel_dict["criterion_answers_count"])
            if hotel_dict["criterion_answers_count"]
            else 0
        )

        # Add criteria answers for this hotel
        hotel_id = hotel_dict["id"]
        hotel_dict["criteria_answers"] = criteria_by_hotel.get(hotel_id, [])

        hotels_list.append(hotel_dict)

    # Create response data
    from datetime import datetime

    response_data = {
        "export_info": {
            "timestamp": datetime.now().isoformat(),
            "filters_applied": {
                "country_id": country_id,
                "city_id": city_id,
                "hotel_id": hotel_id,
            },
            "total_hotels": len(hotels_list),
        },
        "hotels": hotels_list,
    }

    # Return JSON response
    return JsonResponse(
        response_data, json_dumps_params={"indent": 2, "ensure_ascii": False}
    )
