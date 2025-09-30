from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class ReadUserSchema(BaseModel):
    id: int
    firstName: str = Field(validation_alias="first_name")
    lastName: str = Field(validation_alias="last_name")
    middleName: str = Field(default="")
    email: str
    phone: str
    dateOfBirth: date = Field(validation_alias="dob")
    registrationDate: datetime = Field(validation_alias="created_at")
    secretGuestStatus: str = Field(default="Активный секретный гость")

    model_config = ConfigDict(
        from_attributes=True,
        json_encoders={
            date: lambda v: v.strftime("%d.%m.%Y"),
            datetime: lambda v: v.strftime("%d.%m.%Y"),
        },
    )
