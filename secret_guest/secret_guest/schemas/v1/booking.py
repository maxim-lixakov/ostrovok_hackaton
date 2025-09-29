from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict

BOOKING_STATUS = Literal["pending", "ongoing"]


class ReadBookingSchema(BaseModel):
    id: int
    user_id: int
    hotel_id: int
    since: date
    until: date
    code: str
    status: BOOKING_STATUS

    model_config = ConfigDict(from_attributes=True)


class BookingListSchema(BaseModel):
    bookings: list[ReadBookingSchema]
