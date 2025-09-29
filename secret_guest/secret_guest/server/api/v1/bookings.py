import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.booking import (
    BookingListSchema,
)
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Bookings"])


@router.get("/bookings")
async def get_bookings(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> BookingListSchema:
    bookings = await unit_of_work.booking.get_all()
    return BookingListSchema(bookings=bookings)
