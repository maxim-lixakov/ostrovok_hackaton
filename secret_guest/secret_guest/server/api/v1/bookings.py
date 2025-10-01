import logging

from fastapi import APIRouter, Depends, HTTPException

from secret_guest.schemas.v1.booking import BookingDetailSchema, BookingListSchema
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Bookings"], dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))])


@router.get("/bookings/", response_model=list[BookingListSchema])
async def get_bookings(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
    token: dict = Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"])),
):
    bookings = await unit_of_work.booking.get_user_bookings(user_id=int(token["user_id"]))
    return [BookingListSchema.from_orm_obj(b) for b in bookings]


@router.get("/bookings/{booking_id}/", response_model=BookingDetailSchema)
async def reservation_detail(
    booking_id: int,
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    booking = await unit_of_work.booking.get_booking_with_hotel(booking_id)
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")
    return BookingDetailSchema.from_orm_obj(booking)
