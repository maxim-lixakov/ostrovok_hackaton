from pydantic import BaseModel, Field


class S3Settings(BaseModel):
    bucket_name: str = Field(default="secret-guest-photos")
    region: str = Field(default="us-east-1")
    access_key_id: str = Field(default="")
    secret_access_key: str = Field(default="")
    endpoint_url: str | None = Field(default=None)  # For custom S3-compatible services
