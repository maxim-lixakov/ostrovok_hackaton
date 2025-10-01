from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from secret_guest.server.settings.auth import AuthSettings
from secret_guest.server.settings.server import ServerSettings
from secret_guest.settings import DatabaseSettings, LoggingSettings


class ServerAppSettings(BaseSettings):
    database: DatabaseSettings
    auth: AuthSettings
    server: ServerSettings = Field(default_factory=ServerSettings)
    logging: LoggingSettings = Field(default_factory=LoggingSettings)

    model_config = SettingsConfigDict(
        env_prefix="SECRET_GUEST__",
        env_nested_delimiter="__",
    )
