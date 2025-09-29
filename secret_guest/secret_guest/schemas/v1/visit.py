from typing import Literal

from pydantic import BaseModel, ConfigDict

VISIT_STATUS = Literal["pending", "active", "canceled", "completed"]  # TODO: think here


class ReadVisitSchema(BaseModel):
    id: int
    booking_id: int
    status: VISIT_STATUS

    model_config = ConfigDict(from_attributes=True)


class VisitListSchema(BaseModel):
    visits: list[ReadVisitSchema]
