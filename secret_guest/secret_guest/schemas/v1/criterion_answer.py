from pydantic import BaseModel, ConfigDict


class ReadCriterionAnswerSchema(BaseModel):
    id: int
    criterion_id: int
    visit_id: int
    rate: int | None = None  # TODO: think here & fix all optional fields
    comment: str

    model_config = ConfigDict(from_attributes=True)


class CriterionAnswerListSchema(BaseModel):
    criteria_answers: list[ReadCriterionAnswerSchema]
