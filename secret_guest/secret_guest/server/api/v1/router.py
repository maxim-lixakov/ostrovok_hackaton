from fastapi import APIRouter

from secret_guest.server.api.v1.auth import router as auth_router
from secret_guest.server.api.v1.eligibility import router as eligibility_router
from secret_guest.server.api.v1.bookings import router as booking_router
from secret_guest.server.api.v1.cities import router as city_router
from secret_guest.server.api.v1.countries import router as country_router
from secret_guest.server.api.v1.criteria import router as criterion_router
from secret_guest.server.api.v1.criteria_answers import (
    router as criterion_answer_router,
)
from secret_guest.server.api.v1.estimation import router as estimation_router
from secret_guest.server.api.v1.health import router as health_router
from secret_guest.server.api.v1.hotels import router as hotel_router
from secret_guest.server.api.v1.reservations import router as reservation_router
from secret_guest.server.api.v1.promocodes import router as promocode_router
from secret_guest.server.api.v1.roles import router as role_router
from secret_guest.server.api.v1.users import router as user_router
from secret_guest.server.api.v1.visits import router as visit_router

router = APIRouter(prefix="/v1")
router.include_router(auth_router)
router.include_router(eligibility_router)
router.include_router(booking_router)
router.include_router(criterion_router)
router.include_router(country_router)
router.include_router(city_router)
router.include_router(health_router)
router.include_router(hotel_router)
router.include_router(reservation_router)
router.include_router(promocode_router)
router.include_router(criterion_answer_router)
router.include_router(role_router)
router.include_router(estimation_router)
router.include_router(visit_router)
router.include_router(user_router)
