from datetime import date

from pydantic import BaseModel, Field


def map_status(status: str) -> str:
    match status:
        case "pending":
            return "confirmed"
        case "ongoing":
            return "pending"
        case _:
            return status


class BookingBaseSchema(BaseModel):
    id: int
    hotelName: str
    hotelLocation: str
    checkInDate: date
    checkOutDate: date
    status: str
    bookingReference: str


class BookingListSchema(BookingBaseSchema):
    reservationUrl: str = Field(..., alias="reservationUrl")

    @classmethod
    def from_orm_obj(cls, b) -> "BookingListSchema":
        return cls(
            id=b.id,
            hotelName=b.hotel.name,
            hotelLocation=f"{b.hotel.city.name}, {b.hotel.city.country.name}",
            checkInDate=b.since,
            checkOutDate=b.until,
            status=map_status(b.status),
            bookingReference=b.code,
            reservationUrl=b.hotel.url,
        )


class BookingDetailSchema(BookingBaseSchema):
    hotelUrl: str = Field(..., alias="hotelUrl")

    @classmethod
    def from_orm_obj(cls, b) -> "BookingDetailSchema":
        return cls(
            id=b.id,
            hotelName=b.hotel.name,
            hotelLocation=f"{b.hotel.city.name}, {b.hotel.city.country.name}",
            checkInDate=b.since,
            checkOutDate=b.until,
            status=map_status(b.status),
            bookingReference=b.code,
            hotelUrl=b.hotel.url,
        )
