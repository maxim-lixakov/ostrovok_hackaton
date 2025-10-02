from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

VISIT_STATUS = Literal["pending", "active", "canceled", "completed"]  # TODO: think here


class ReadVisitSchema(BaseModel):
    id: int
    hotelName: str
    hotelLocation: str
    checkInDate: str
    checkOutDate: str
    averageRating: float | None = None
    status: str = Field(default="completed")
    estimationUrl: str


class VisitListSchema(BaseModel):
    visits: list[ReadVisitSchema]


class VisitFieldSchema(BaseModel):
    id: str
    name: str
    rating: int
    comment: str | None = None
    photos: list[str] | None = None  # Base64 encoded images

    model_config = ConfigDict(extra="allow")


class VisitDetailSchema(BaseModel):
    id: int
    hotelName: str
    hotelLocation: str
    checkInDate: str
    checkOutDate: str
    averageRating: float | None = None
    fields: list[VisitFieldSchema]
    recommendation: str


class CreateVisitSchema(BaseModel):
    reservationId: int
    fields: list[VisitFieldSchema]
