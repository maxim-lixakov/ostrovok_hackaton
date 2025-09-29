from pydantic import BaseModel, ConfigDict


class ReadHotelSchema(BaseModel):
    id: int
    city: str
    country: str
    name: str
    rating: float
    url: str

    model_config = ConfigDict(from_attributes=True)


class HotelListSchema(BaseModel):
    hotels: list[ReadHotelSchema]
