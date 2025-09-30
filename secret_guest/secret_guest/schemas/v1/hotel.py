from pydantic import BaseModel, ConfigDict, Field


class ReadHotelSchema(BaseModel):
    id: int
    city: str
    country: str
    name: str
    averageRating: float = Field(validation_alias="rating")
    hotelUrl: str = Field(validation_alias="url")

    model_config = ConfigDict(from_attributes=True)


class HotelListSchema(BaseModel):
    hotels: list[ReadHotelSchema]
