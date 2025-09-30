import logging

from fastapi import APIRouter
from pydantic import BaseModel

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Eligibility"])


class EmptyPayload(BaseModel):
    pass


@router.post("/check-eligibility/")
async def check_eligibility(_: EmptyPayload | None = None):
    # Mirror Django logic: eligible if rating>=4.0 and bookings>=5
    # Hardcoded profile like in Django example
    ostrovok_rating = 4.8
    booking_count = 25

    is_eligible = ostrovok_rating >= 4.0 and booking_count >= 5
    if is_eligible:
        return {
            "eligible": True,
            "message": 'Вы подходите для участия в программе "Секретный гость"!',
        }

    reasons: list[str] = []
    if ostrovok_rating < 4.0:
        reasons.append(
            f"Рейтинг в Островке должен быть не менее 4.0 (у вас {ostrovok_rating:.1f})",
        )
    if booking_count < 5:
        reasons.append(
            f"Количество бронирований должно быть не менее 5 (у вас {booking_count})",
        )

    return {
        "eligible": False,
        "reasons": reasons,
        "message": "К сожалению, вы пока не подходите для участия в программе",
    }


@router.post("/apply-secret-guest/")
async def apply_secret_guest(_: EmptyPayload | None = None):
    # Hardcode success response similar to Django
    return {
        "message": "Заявка успешно подана",
        "application_id": 1001,
    }


