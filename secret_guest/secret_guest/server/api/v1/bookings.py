import logging

from fastapi import APIRouter, Depends

from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Bookings"])


@router.get("/bookings/")
async def get_bookings(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
    token: dict = Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"])),
):
    bookings = await unit_of_work.booking.get_user_bookings(user_id=int(token["user_id"]))
    hotels_rows = await unit_of_work.hotel.get_all()
    # Build lookup: hotel_id -> {name, city, country, url}
    hotel_by_id: dict[int, dict] = {}
    for row in hotels_rows:
        # row supports attribute access (selected columns)
        hotel_by_id[getattr(row, "id")] = {
            "name": getattr(row, "name"),
            "city": getattr(row, "city"),
            "country": getattr(row, "country"),
            "url": getattr(row, "url", None),
        }

    def map_status(status: str) -> str:
        if status == "pending":
            return "confirmed"
        if status == "ongoing":
            return "pending"
        return status

    result: list[dict] = []
    for b in bookings:
        hotel_info = hotel_by_id.get(getattr(b, "hotel_id"), {})
        result.append(
            {
                "id": getattr(b, "id"),
                "hotelName": hotel_info.get("name", ""),
                "hotelLocation": (f"{hotel_info.get('city', '')}, " f"{hotel_info.get('country', '')}"),
                "checkInDate": str(getattr(b, "since")),
                "checkOutDate": str(getattr(b, "until")),
                "status": map_status(getattr(b, "status", "pending")),
                "bookingReference": getattr(b, "code"),
                "reservationUrl": hotel_info.get("url", ""),
            },
        )

    return result
