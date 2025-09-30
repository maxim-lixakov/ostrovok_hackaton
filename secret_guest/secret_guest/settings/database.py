from pydantic import BaseModel, ConfigDict


class DatabaseSettings(BaseModel):
    url: str

    model_config = ConfigDict(extra="allow")
