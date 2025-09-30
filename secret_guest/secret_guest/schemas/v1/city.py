from pydantic import BaseModel, ConfigDict


class ReadCitySchema(BaseModel):
    id: int
    name: str
    country_id: int

    model_config = ConfigDict(from_attributes=True)


class CityListSchema(BaseModel):
    cities: list[ReadCitySchema]
