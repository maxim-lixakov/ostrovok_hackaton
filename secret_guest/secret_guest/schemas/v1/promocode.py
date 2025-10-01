from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class ReadPromocodeSchema(BaseModel):
    id: int
    code: str
    description: str
    validUntil: date = Field(validation_alias="expiration_date")
    discount: int = Field(validation_alias="discount_rate")
    isUsed: bool = False

    model_config = ConfigDict(from_attributes=True, populate_by_name=True)


class PromocodeListSchema(BaseModel):
    promocodes: list[ReadPromocodeSchema]
