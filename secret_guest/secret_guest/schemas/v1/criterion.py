from pydantic import BaseModel, ConfigDict


class ReadCriteriaSchema(BaseModel):
    id: int
    name: str
    description: str

    model_config = ConfigDict(from_attributes=True)


class CriteriaListSchema(BaseModel):
    criteria: list[ReadCriteriaSchema]
