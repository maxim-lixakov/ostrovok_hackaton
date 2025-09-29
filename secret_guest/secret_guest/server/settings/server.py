from pydantic import BaseModel, Field


class ServerSettings(BaseModel):
    debug: bool = Field(default=False)
