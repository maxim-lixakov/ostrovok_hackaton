from pydantic import BaseModel, EmailStr


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class UserOutSchema(BaseModel):
    id: int
    email: EmailStr
    first_name: str
    last_name: str

    class Config:
        from_attributes = True


class LoginResponseSchema(BaseModel):
    token: str
    user: UserOutSchema


class ProfileOutSchema(BaseModel):
    ostrovok_rating: float
    booking_count: int
    is_secret_guest: bool


class MeResponse(BaseModel):
    user: UserOutSchema
    profile: ProfileOutSchema
