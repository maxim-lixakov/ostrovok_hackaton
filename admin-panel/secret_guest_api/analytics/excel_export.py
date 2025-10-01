"""
Excel export functionality for hotel analytics data.
"""

from datetime import datetime
from io import BytesIO

from django.db import connection
from django.http import HttpResponse
from django.views.decorators.cache import never_cache
from django.views.decorators.csrf import csrf_exempt

try:
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    openpyxl = None


@csrf_exempt
@never_cache
def hotel_analytics_export_excel(request):
    """Export filtered hotel data as Excel file."""
    if not openpyxl:
        return HttpResponse(
            "Excel export not available. Please install openpyxl.",
            status=500,
            content_type="text/plain",
        )

    # Get filter parameters
    country_id = request.GET.get("country_id")
    city_id = request.GET.get("city_id")
    hotel_id = request.GET.get("hotel_id")

    # Get the same data as JSON export
    hotels_data, criteria_data = _get_hotel_analytics_data(
        country_id, city_id, hotel_id
    )

    # Create Excel workbook
    wb = openpyxl.Workbook()

    # Remove default sheet
    wb.remove(wb.active)

    # Create summary sheet
    _create_summary_sheet(wb, hotels_data, country_id, city_id, hotel_id)

    # Create hotels sheet
    _create_hotels_sheet(wb, hotels_data)

    # Create criteria answers sheet
    _create_criteria_sheet(wb, criteria_data)

    # Create response
    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    response["Content-Disposition"] = (
        f"attachment; filename=hotels_analytics_{timestamp}.xlsx"
    )

    # Save workbook to response
    buffer = BytesIO()
    wb.save(buffer)
    buffer.seek(0)
    response.write(buffer.getvalue())
    buffer.close()

    return response


def _get_hotel_analytics_data(country_id, city_id, hotel_id):
    """Get hotel analytics data from database."""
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
        criteria_data = cursor.fetchall()

    return hotels_data, criteria_data


def _create_summary_sheet(wb, hotels_data, country_id, city_id, hotel_id):
    """Create summary sheet with export information."""
    ws = wb.create_sheet("Summary", 0)

    # Headers
    headers = [
        "Export Information",
        "Value",
    ]

    # Data
    data = [
        ["Export Date", datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        ["Country ID", country_id or "All"],
        ["City ID", city_id or "All"],
        ["Hotel ID", hotel_id or "All"],
        ["Total Hotels", len(hotels_data)],
        ["Total Criteria Answers", sum(row[11] for row in hotels_data if row[11])],
    ]

    # Write headers
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(
            start_color="366092", end_color="366092", fill_type="solid"
        )
        cell.alignment = Alignment(horizontal="center")

    # Write data
    for row, (label, value) in enumerate(data, 2):
        ws.cell(row=row, column=1, value=label)
        ws.cell(row=row, column=2, value=value)

    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except (TypeError, ValueError):
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width


def _create_hotels_sheet(wb, hotels_data):
    """Create hotels sheet with hotel information."""
    ws = wb.create_sheet("Hotels")

    # Headers
    headers = [
        "Hotel ID",
        "Hotel Name",
        "Rating",
        "Ostrovok URL",
        "City",
        "Country",
        "Country Code",
        "Booking Count",
        "Avg Criterion Rating",
        "Criteria Answers Count",
    ]

    # Write headers
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(
            start_color="366092", end_color="366092", fill_type="solid"
        )
        cell.alignment = Alignment(horizontal="center")

    # Write data
    for row_idx, hotel in enumerate(hotels_data, 2):
        # Ensure URL is valid for Ostrovok
        url = hotel[3] if hotel[3] else ""
        if url and not url.startswith("http"):
            url = (
                f"https://ostrovok.ru{url}"
                if url.startswith("/")
                else f"https://ostrovok.ru/{url}"
            )

        row_data = [
            hotel[0],  # ID
            hotel[1],  # Name
            float(hotel[2]) if hotel[2] else None,  # Rating
            url,  # URL
            hotel[4],  # City
            hotel[6],  # Country
            hotel[7],  # Country Code
            int(hotel[9]) if hotel[9] else 0,  # Booking Count
            float(hotel[10]) if hotel[10] else None,  # Avg Rating
            int(hotel[11]) if hotel[11] else 0,  # Criteria Count
        ]

        for col, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col, value=value)

    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except (TypeError, ValueError):
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width


def _create_criteria_sheet(wb, criteria_data):
    """Create criteria answers sheet with detailed information."""
    ws = wb.create_sheet("Criteria Answers")

    # Headers
    headers = [
        "Hotel ID",
        "Hotel Name",
        "Criterion ID",
        "Criterion Name",
        "Criterion Description",
        "Answer ID",
        "Rate",
        "Comment",
        "Answer Date",
        "Visit ID",
        "Visit Status",
        "Booking ID",
        "Booking Code",
        "Booking Since",
        "Booking Until",
        "User ID",
        "User Name",
        "User Email",
        "Photo Count",
    ]

    # Write headers
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True)
        cell.fill = PatternFill(
            start_color="366092", end_color="366092", fill_type="solid"
        )
        cell.alignment = Alignment(horizontal="center")

    # Process and write data
    for row_idx, criteria in enumerate(criteria_data, 2):
        # Count photos (assuming one photo per row for now)
        photo_count = 1 if criteria[20] and criteria[21] else 0

        row_data = [
            criteria[0],  # Hotel ID
            criteria[1],  # Hotel Name
            criteria[2],  # Criterion ID
            criteria[3],  # Criterion Name
            criteria[4],  # Criterion Description
            criteria[5],  # Answer ID
            int(criteria[6]) if criteria[6] else None,  # Rate
            criteria[7],  # Comment
            criteria[8].isoformat() if criteria[8] else None,  # Answer Date
            criteria[9],  # Visit ID
            criteria[10],  # Visit Status
            criteria[11],  # Booking ID
            criteria[12],  # Booking Code
            criteria[13].isoformat() if criteria[13] else None,  # Booking Since
            criteria[14].isoformat() if criteria[14] else None,  # Booking Until
            criteria[15],  # User ID
            f"{criteria[16]} {criteria[17]}".strip(),  # User Name
            criteria[18],  # User Email
            photo_count,  # Photo Count
        ]

        for col, value in enumerate(row_data, 1):
            ws.cell(row=row_idx, column=col, value=value)

    # Auto-adjust column widths
    for column in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column[0].column)
        for cell in column:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(str(cell.value))
            except (TypeError, ValueError):
                pass
        adjusted_width = min(max_length + 2, 50)
        ws.column_dimensions[column_letter].width = adjusted_width
