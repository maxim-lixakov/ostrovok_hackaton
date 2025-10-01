from django.contrib import admin
from django.db.models import Avg, Count
from django.db.models.functions import TruncMonth
from django.shortcuts import render
from django.utils.html import format_html

from .models import (
    Booking,
    City,
    Country,
    Criterion,
    CriterionAnswer,
    CriterionAnswerPhoto,
    Hotel,
    Promocode,
    Role,
    User,
    UserRole,
    Visit,
)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "city_count",
        "hotel_count",
        "created_at",
    ]
    search_fields = ["name"]
    list_filter = ["created_at"]
    ordering = ["name"]

    def city_count(self, obj):
        return obj.cities.count()

    city_count.short_description = "Cities"

    def hotel_count(self, obj):
        return Hotel.objects.filter(
            city__country=obj
        ).count()

    hotel_count.short_description = "Hotels"


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "country",
        "hotel_count",
        "created_at",
    ]
    search_fields = ["name", "country__name"]
    list_filter = ["country", "created_at"]
    ordering = ["country__name", "name"]

    def hotel_count(self, obj):
        return obj.hotels.count()

    hotel_count.short_description = "Hotels"


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "city",
        "rating",
        "booking_count",
        "avg_rating",
        "created_at",
    ]
    search_fields = [
        "name",
        "city__name",
        "city__country__name",
    ]
    list_filter = ["city__country", "city", "created_at"]
    ordering = ["name"]

    def booking_count(self, obj):
        return obj.bookings.count()

    booking_count.short_description = "Bookings"

    def avg_rating(self, obj):
        # Calculate average rating from criterion answers
        avg = CriterionAnswer.objects.filter(
            visit__booking__hotel=obj
        ).aggregate(avg_rating=Avg("rate"))["avg_rating"]
        return f"{avg:.2f}" if avg else "N/A"

    avg_rating.short_description = "Avg Rating"


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ["name", "user_count", "created_at"]
    search_fields = ["name"]
    list_filter = ["created_at"]

    def user_count(self, obj):
        return obj.user_roles.count()

    user_count.short_description = "Users"


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ["user", "role", "created_at"]
    search_fields = [
        "user__email",
        "user__first_name",
        "user__last_name",
        "role__name",
    ]
    list_filter = ["role", "created_at"]
    autocomplete_fields = ["user", "role"]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = [
        "code",
        "user",
        "hotel",
        "since",
        "until",
        "status",
        "visit_count",
        "created_at",
    ]
    search_fields = [
        "code",
        "user__email",
        "user__first_name",
        "user__last_name",
        "hotel__name",
    ]
    list_filter = [
        "status",
        "hotel__city__country",
        "hotel__city",
        "created_at",
    ]
    autocomplete_fields = ["user", "hotel"]
    date_hierarchy = "created_at"

    def visit_count(self, obj):
        return obj.visits.count()

    visit_count.short_description = "Visits"


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "booking",
        "status",
        "criteria_count",
        "avg_rating",
        "created_at",
    ]
    search_fields = [
        "booking__code",
        "booking__user__email",
        "booking__hotel__name",
    ]
    list_filter = [
        "status",
        "booking__hotel__city__country",
        "created_at",
    ]
    autocomplete_fields = ["booking"]
    date_hierarchy = "created_at"

    def criteria_count(self, obj):
        return obj.criteria_answers.count()

    criteria_count.short_description = "Criteria"

    def avg_rating(self, obj):
        avg = obj.criteria_answers.aggregate(
            avg_rating=Avg("rate")
        )["avg_rating"]
        return f"{avg:.2f}" if avg else "N/A"

    avg_rating.short_description = "Avg Rating"


@admin.register(Criterion)
class CriterionAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "answer_count",
        "avg_rating",
        "created_at",
    ]
    search_fields = ["name", "description"]
    list_filter = ["created_at"]

    def answer_count(self, obj):
        return obj.answers.count()

    answer_count.short_description = "Answers"

    def avg_rating(self, obj):
        avg = obj.answers.aggregate(avg_rating=Avg("rate"))[
            "avg_rating"
        ]
        return f"{avg:.2f}" if avg else "N/A"

    avg_rating.short_description = "Avg Rating"


@admin.register(CriterionAnswer)
class CriterionAnswerAdmin(admin.ModelAdmin):
    list_display = [
        "criterion",
        "visit",
        "rate",
        "has_comment",
        "photo_count",
        "created_at",
    ]
    search_fields = [
        "criterion__name",
        "visit__booking__code",
        "comment",
    ]
    list_filter = [
        "criterion",
        "rate",
        "visit__booking__hotel__city__country",
        "created_at",
    ]
    autocomplete_fields = ["criterion", "visit"]
    date_hierarchy = "created_at"

    def has_comment(self, obj):
        return bool(obj.comment)

    has_comment.boolean = True
    has_comment.short_description = "Has Comment"

    def photo_count(self, obj):
        return obj.photos.count()

    photo_count.short_description = "Photos"


@admin.register(CriterionAnswerPhoto)
class CriterionAnswerPhotoAdmin(admin.ModelAdmin):
    list_display = [
        "criterion_answer",
        "s3_url_link",
        "created_at",
    ]
    search_fields = [
        "criterion_answer__criterion__name",
        "s3_url",
    ]
    list_filter = ["created_at"]
    autocomplete_fields = ["criterion_answer"]

    def s3_url_link(self, obj):
        return format_html(
            '<a href="{}" target="_blank">View Photo</a>',
            obj.s3_url,
        )

    s3_url_link.short_description = "Photo"


@admin.register(Promocode)
class PromocodeAdmin(admin.ModelAdmin):
    list_display = [
        "code",
        "discount_display",
        "is_active",
        "usage_count",
        "created_at",
    ]
    search_fields = ["code"]
    list_filter = ["is_active", "created_at"]
    date_hierarchy = "created_at"

    def discount_display(self, obj):
        if obj.discount_percentage:
            return f"{obj.discount_percentage}%"
        elif obj.discount_amount:
            return f"${obj.discount_amount}"
        return "N/A"

    discount_display.short_description = "Discount"

    def usage_count(self, obj):
        return f"{obj.used_count}/{obj.usage_limit or '∞'}"

    usage_count.short_description = "Usage"


# Custom User Admin
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = [
        "email",
        "first_name",
        "last_name",
        "phone",
        "booking_count",
        "is_active",
        "created_at",
    ]
    search_fields = ["email", "first_name", "last_name"]
    list_filter = ["is_active", "is_staff", "created_at"]
    date_hierarchy = "created_at"
    ordering = ["-created_at"]

    def booking_count(self, obj):
        return obj.bookings.count()

    booking_count.short_description = "Bookings"


# Analytics Dashboard


def analytics_view(request):
    """Main analytics dashboard view"""
    # Get analytics data
    context = {
        "title": "Analytics Dashboard",
        "total_users": User.objects.count(),
        "total_bookings": Booking.objects.count(),
        "total_visits": Visit.objects.count(),
        "total_hotels": Hotel.objects.count(),
        "total_countries": Country.objects.count(),
        "total_cities": City.objects.count(),
        "total_criteria": Criterion.objects.count(),
        "total_answers": CriterionAnswer.objects.count(),
    }

    # Booking status distribution
    booking_status = Booking.objects.values(
        "status"
    ).annotate(count=Count("id"))
    context["booking_status"] = list(booking_status)

    # Visit status distribution
    visit_status = Visit.objects.values("status").annotate(
        count=Count("id")
    )
    context["visit_status"] = list(visit_status)

    # Average ratings by criterion
    criterion_ratings = (
        Criterion.objects.annotate(
            avg_rating=Avg("answers__rate"),
            answer_count=Count("answers"),
        )
        .filter(answer_count__gt=0)
        .order_by("-avg_rating")
    )
    context["criterion_ratings"] = criterion_ratings

    # Top hotels by bookings
    top_hotels = Hotel.objects.annotate(
        booking_count=Count("bookings")
    ).order_by("-booking_count")[:10]
    context["top_hotels"] = top_hotels

    # Recent activity
    recent_bookings = Booking.objects.select_related(
        "user", "hotel"
    ).order_by("-created_at")[:10]
    context["recent_bookings"] = recent_bookings

    return render(request, "admin/analytics.html", context)


def booking_analytics_view(request):
    """Booking analytics dashboard"""
    context = {
        "title": "Booking Analytics",
        "total_bookings": Booking.objects.count(),
        "pending_bookings": Booking.objects.filter(
            status="pending"
        ).count(),
        "confirmed_bookings": Booking.objects.filter(
            status="confirmed"
        ).count(),
        "completed_bookings": Booking.objects.filter(
            status="completed"
        ).count(),
        "cancelled_bookings": Booking.objects.filter(
            status="cancelled"
        ).count(),
    }

    # Booking trends by month

    monthly_bookings = (
        Booking.objects.annotate(
            month=TruncMonth("created_at")
        )
        .values("month")
        .annotate(count=Count("id"))
        .order_by("month")
    )
    context["monthly_bookings"] = list(monthly_bookings)

    # Bookings by hotel
    hotel_bookings = Hotel.objects.annotate(
        booking_count=Count("bookings")
    ).order_by("-booking_count")[:10]
    context["hotel_bookings"] = hotel_bookings

    return render(
        request, "admin/analytics_bookings.html", context
    )


def hotel_analytics_view(request):
    """Hotel performance analytics"""
    context = {
        "title": "Hotel Performance Analytics",
        "total_hotels": Hotel.objects.count(),
    }

    # Hotels with most bookings
    top_hotels = Hotel.objects.annotate(
        booking_count=Count("bookings"),
        avg_rating=Avg(
            "bookings__visits__criteria_answers__rate"
        ),
    ).order_by("-booking_count")[:10]
    context["top_hotels"] = top_hotels

    # Hotels by city
    city_hotels = City.objects.annotate(
        hotel_count=Count("hotels")
    ).order_by("-hotel_count")[:10]
    context["city_hotels"] = city_hotels

    return render(
        request, "admin/analytics_hotels.html", context
    )


def user_analytics_view(request):
    """User statistics analytics"""
    context = {
        "title": "User Statistics Analytics",
        "total_users": User.objects.count(),
        "active_users": User.objects.filter(
            is_active=True
        ).count(),
        "staff_users": User.objects.filter(
            is_staff=True
        ).count(),
    }

    # Users with most bookings
    top_users = User.objects.annotate(
        booking_count=Count("bookings")
    ).order_by("-booking_count")[:10]
    context["top_users"] = top_users

    # User registration trends

    monthly_users = (
        User.objects.annotate(
            month=TruncMonth("created_at")
        )
        .values("month")
        .annotate(count=Count("id"))
        .order_by("month")
    )
    context["monthly_users"] = list(monthly_users)

    return render(
        request, "admin/analytics_users.html", context
    )
