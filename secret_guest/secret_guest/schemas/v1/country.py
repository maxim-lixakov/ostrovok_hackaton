from pydantic import BaseModel, ConfigDict


class ReadCountrySchema(BaseModel):
    id: int
    name: str
    code: str

    model_config = ConfigDict(from_attributes=True)


class CountryListSchema(BaseModel):
    countries: list[ReadCountrySchema]
