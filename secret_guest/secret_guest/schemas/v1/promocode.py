from datetime import date

from pydantic import BaseModel, ConfigDict


class ReadPromocodeSchema(BaseModel):
    id: int
    code: str
    description: str
    expiration_date: date
    discount_rate: int

    model_config = ConfigDict(from_attributes=True)


class PromocodeListSchema(BaseModel):
    promocodes: list[ReadPromocodeSchema]
