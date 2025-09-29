from typing import Literal

from pydantic import BaseModel, ConfigDict

ROLE_TYPE = Literal["user", "secret_guest", "manager"]


class ReadRoleSchema(BaseModel):
    id: int
    name: ROLE_TYPE

    model_config = ConfigDict(from_attributes=True)


class RoleListSchema(BaseModel):
    roles: list[ReadRoleSchema]
