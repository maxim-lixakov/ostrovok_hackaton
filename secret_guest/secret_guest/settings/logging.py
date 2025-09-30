from typing import Literal

from pydantic import BaseModel


class LoggingSettings(BaseModel):
    level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    format: str = "%(levelname)s: %(asctime)s - %(name)s - %(message)s"
