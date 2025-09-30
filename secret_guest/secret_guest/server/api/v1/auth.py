import logging

from fastapi import APIRouter
from pydantic import BaseModel

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Auth"])


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/auth/login/")
async def login(payload: LoginRequest):
    # Django-compatible response shape; token can be mocked
    return {
        "token": "mocked-token",
        "user": {
            "id": 1,
            "email": payload.email,
            "first_name": "Анна",
            "last_name": "Симонова",
        },
    }


@router.get("/auth/me/")
async def me():
    # Django-compatible response shape with profile fields
    return {
        "user": {
            "id": 1,
            "email": "anna.smirnova@example.com",
            "first_name": "Анна",
            "last_name": "Симонова",
        },
        "profile": {
            "ostrovok_rating": 4.8,
            "booking_count": 25,
            "is_secret_guest": True,
        },
    }


