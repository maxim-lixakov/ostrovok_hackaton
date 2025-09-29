from pydantic import BaseModel, EmailStr


class TokenSchema(BaseModel):
    access_token: str
    token_type: str
    expires_in: int


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str
