from django.contrib import admin
from django.db.models import Count, Avg, Q
from django.utils.html import format_html
from django.urls import path
from django.shortcuts import render
from django.db import connection
from .models import (
    User, Country, City, Hotel, Role, UserRole, Booking, Visit, 
    Criterion, CriterionAnswer, CriterionAnswerPhoto, Promocode
)


@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ['name', 'city_count', 'hotel_count', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']
    ordering = ['name']

    def city_count(self, obj):
        return obj.cities.count()
    city_count.short_description = 'Cities'

    def hotel_count(self, obj):
        return Hotel.objects.filter(city__country=obj).count()
    hotel_count.short_description = 'Hotels'


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ['name', 'country', 'hotel_count', 'created_at']
    search_fields = ['name', 'country__name']
    list_filter = ['country', 'created_at']
    ordering = ['country__name', 'name']

    def hotel_count(self, obj):
        return obj.hotels.count()
    hotel_count.short_description = 'Hotels'


@admin.register(Hotel)
class HotelAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'rating', 'booking_count', 'avg_rating', 'created_at']
    search_fields = ['name', 'city__name', 'city__country__name']
    list_filter = ['city__country', 'city', 'created_at']
    ordering = ['name']

    def booking_count(self, obj):
        return obj.bookings.count()
    booking_count.short_description = 'Bookings'

    def avg_rating(self, obj):
        # Calculate average rating from criterion answers
        avg = CriterionAnswer.objects.filter(
            visit__booking__hotel=obj
        ).aggregate(avg_rating=Avg('rate'))['avg_rating']
        return f"{avg:.2f}" if avg else "N/A"
    avg_rating.short_description = 'Avg Rating'


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ['name', 'user_count', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']

    def user_count(self, obj):
        return obj.user_roles.count()
    user_count.short_description = 'Users'


@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'created_at']
    search_fields = ['user__email', 'user__first_name', 'user__last_name', 'role__name']
    list_filter = ['role', 'created_at']
    autocomplete_fields = ['user', 'role']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['code', 'user', 'hotel', 'since', 'until', 'status', 'visit_count', 'created_at']
    search_fields = ['code', 'user__email', 'user__first_name', 'user__last_name', 'hotel__name']
    list_filter = ['status', 'hotel__city__country', 'hotel__city', 'created_at']
    autocomplete_fields = ['user', 'hotel']
    date_hierarchy = 'created_at'

    def visit_count(self, obj):
        return obj.visits.count()
    visit_count.short_description = 'Visits'


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ['id', 'booking', 'status', 'criteria_count', 'avg_rating', 'created_at']
    search_fields = ['booking__code', 'booking__user__email', 'booking__hotel__name']
    list_filter = ['status', 'booking__hotel__city__country', 'created_at']
    autocomplete_fields = ['booking']
    date_hierarchy = 'created_at'

    def criteria_count(self, obj):
        return obj.criteria_answers.count()
    criteria_count.short_description = 'Criteria'

    def avg_rating(self, obj):
        avg = obj.criteria_answers.aggregate(avg_rating=Avg('rate'))['avg_rating']
        return f"{avg:.2f}" if avg else "N/A"
    avg_rating.short_description = 'Avg Rating'


@admin.register(Criterion)
class CriterionAdmin(admin.ModelAdmin):
    list_display = ['name', 'answer_count', 'avg_rating', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']

    def answer_count(self, obj):
        return obj.answers.count()
    answer_count.short_description = 'Answers'

    def avg_rating(self, obj):
        avg = obj.answers.aggregate(avg_rating=Avg('rate'))['avg_rating']
        return f"{avg:.2f}" if avg else "N/A"
    avg_rating.short_description = 'Avg Rating'


@admin.register(CriterionAnswer)
class CriterionAnswerAdmin(admin.ModelAdmin):
    list_display = ['criterion', 'visit', 'rate', 'has_comment', 'photo_count', 'created_at']
    search_fields = ['criterion__name', 'visit__booking__code', 'comment']
    list_filter = ['criterion', 'rate', 'visit__booking__hotel__city__country', 'created_at']
    autocomplete_fields = ['criterion', 'visit']
    date_hierarchy = 'created_at'

    def has_comment(self, obj):
        return bool(obj.comment)
    has_comment.boolean = True
    has_comment.short_description = 'Has Comment'

    def photo_count(self, obj):
        return obj.photos.count()
    photo_count.short_description = 'Photos'


@admin.register(CriterionAnswerPhoto)
class CriterionAnswerPhotoAdmin(admin.ModelAdmin):
    list_display = ['criterion_answer', 's3_url_link', 'created_at']
    search_fields = ['criterion_answer__criterion__name', 's3_url']
    list_filter = ['created_at']
    autocomplete_fields = ['criterion_answer']

    def s3_url_link(self, obj):
        return format_html('<a href="{}" target="_blank">View Photo</a>', obj.s3_url)
    s3_url_link.short_description = 'Photo'


@admin.register(Promocode)
class PromocodeAdmin(admin.ModelAdmin):
    list_display = ['code', 'discount_display', 'is_active', 'usage_count', 'created_at']
    search_fields = ['code']
    list_filter = ['is_active', 'created_at']
    date_hierarchy = 'created_at'

    def discount_display(self, obj):
        if obj.discount_percentage:
            return f"{obj.discount_percentage}%"
        elif obj.discount_amount:
            return f"${obj.discount_amount}"
        return "N/A"
    discount_display.short_description = 'Discount'

    def usage_count(self, obj):
        return f"{obj.used_count}/{obj.usage_limit or '∞'}"
    usage_count.short_description = 'Usage'


# Custom User Admin
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['email', 'first_name', 'last_name', 'phone', 'booking_count', 'is_active', 'created_at']
    search_fields = ['email', 'first_name', 'last_name', 'phone']
    list_filter = ['is_active', 'is_staff', 'created_at']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']

    def booking_count(self, obj):
        return obj.bookings.count()
    booking_count.short_description = 'Bookings'


# Analytics Dashboard
class AnalyticsAdmin(admin.ModelAdmin):
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('analytics/', self.admin_site.admin_view(self.analytics_view), name='analytics'),
        ]
        return custom_urls + urls

    def analytics_view(self, request):
        # Get analytics data
        context = {
            'title': 'Analytics Dashboard',
            'total_users': User.objects.count(),
            'total_bookings': Booking.objects.count(),
            'total_visits': Visit.objects.count(),
            'total_hotels': Hotel.objects.count(),
            'total_countries': Country.objects.count(),
            'total_cities': City.objects.count(),
            'total_criteria': Criterion.objects.count(),
            'total_answers': CriterionAnswer.objects.count(),
        }
        
        # Booking status distribution
        booking_status = Booking.objects.values('status').annotate(count=Count('id'))
        context['booking_status'] = list(booking_status)
        
        # Visit status distribution
        visit_status = Visit.objects.values('status').annotate(count=Count('id'))
        context['visit_status'] = list(visit_status)
        
        # Average ratings by criterion
        criterion_ratings = Criterion.objects.annotate(
            avg_rating=Avg('answers__rate'),
            answer_count=Count('answers')
        ).filter(answer_count__gt=0).order_by('-avg_rating')
        context['criterion_ratings'] = criterion_ratings
        
        # Top hotels by bookings
        top_hotels = Hotel.objects.annotate(
            booking_count=Count('bookings')
        ).order_by('-booking_count')[:10]
        context['top_hotels'] = top_hotels
        
        # Recent activity
        recent_bookings = Booking.objects.select_related('user', 'hotel').order_by('-created_at')[:10]
        context['recent_bookings'] = recent_bookings
        
        return render(request, 'admin/analytics.html', context)


# Register analytics
admin.site.register_view('analytics/', AnalyticsAdmin().analytics_view, 'Analytics Dashboard')
