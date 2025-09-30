import logging

from fastapi import APIRouter
from pydantic import BaseModel

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Reservations"])


class ReserveHotelPayload(BaseModel):
    hotelId: int
    country: str
    city: str


@router.post("/reserve-hotel/")
async def reserve_hotel(payload: ReserveHotelPayload):
    return {
        "success": True,
        "message": "Отель успешно зарезервирован для проверки",
        "reservationId": f"RES_{payload.hotelId}_1",
        "hotelId": payload.hotelId,
        "country": payload.country,
        "city": payload.city,
        "assignedDate": "2024-10-01",
        "status": "confirmed",
    }


@router.get("/reservation/{reservation_id}/")
async def reservation_detail(reservation_id: int):
    return {
        "id": reservation_id,
        "hotelName": "Отель Москва Центр",
        "hotelLocation": "Москва, Россия",
        "checkInDate": "2024-10-15",
        "checkOutDate": "2024-10-17",
        "bookingReference": f"RES_{reservation_id}_123",
        "hotelUrl": "https://ostrovok.ru/hotel/moscow-center/",
        "status": "pending",
    }


@router.post("/reservation/{reservation_id}/check-in/")
async def check_in(reservation_id: int):
    return {
        "success": True,
        "message": "Заселение подтверждено",
        "reservationId": reservation_id,
        "status": "ongoing",
        "checkInTime": "2024-10-15T14:00:00Z",
    }


