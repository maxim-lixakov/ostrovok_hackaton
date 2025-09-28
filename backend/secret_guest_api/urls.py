from django.urls import path

from . import views

urlpatterns = [
    path("auth/login/", views.login, name="login"),
    path("auth/me/", views.me, name="me"),
    path(
        "check-eligibility/",
        views.check_eligibility,
        name="check_eligibility",
    ),
    path(
        "apply-secret-guest/",
        views.apply_secret_guest,
        name="apply_secret_guest",
    ),
    path("hotels/", views.hotels_search, name="hotels_search"),
    path("health/", views.health, name="health"),
    path("profile/", views.profile, name="profile"),
    path("profile/promocodes/", views.profile_promocodes, name="profile_promocodes"),
    path("visit-history/", views.visit_history, name="visit_history"),
    path(
        "estimation/<int:estimation_id>/",
        views.estimation_detail,
        name="estimation_detail",
    ),
    path("countries/", views.countries, name="countries"),
    path("cities/", views.cities, name="cities"),
    path("reserve-hotel/", views.reserve_hotel, name="reserve_hotel"),
    path("active-bookings/", views.active_bookings, name="active_bookings"),
    path(
        "reservation/<int:reservation_id>/",
        views.reservation_detail,
        name="reservation_detail",
    ),
    path(
        "reservation/<int:reservation_id>/check-in/",
        views.check_in,
        name="check_in",
    ),
    path("estimation/submit/", views.submit_estimation, name="submit_estimation"),
]
