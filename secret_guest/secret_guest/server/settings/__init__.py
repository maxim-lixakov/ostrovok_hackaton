from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from secret_guest.server.settings.auth import AuthSettings
from secret_guest.server.settings.server import ServerSettings
from secret_guest.settings import DatabaseSettings, LoggingSettings, S3Settings


class ServerAppSettings(BaseSettings):
    database: DatabaseSettings
    auth: AuthSettings
    server: ServerSettings = Field(default_factory=ServerSettings)
    logging: LoggingSettings = Field(default_factory=LoggingSettings)
    s3: S3Settings = Field(default_factory=S3Settings)

    model_config = SettingsConfigDict(
        env_prefix="SECRET_GUEST__",
        env_nested_delimiter="__",
    )
