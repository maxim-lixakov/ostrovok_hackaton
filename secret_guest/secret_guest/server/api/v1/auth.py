import logging

from fastapi import APIRouter, Depends, HTTPException, status

from secret_guest.schemas.v1.auth import (
    LoginResponseSchema,
    MeResponse,
    ProfileOutSchema,
    UserLoginSchema,
    UserOutSchema,
)
from secret_guest.server.helpers.auth import create_access_token, verify_password
from secret_guest.server.middlewares.auth import get_current_user
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Auth"])


@router.post("/auth/login/", response_model=LoginResponseSchema)
async def login(
    payload: UserLoginSchema,
    uow: UnitOfWork = Depends(UnitOfWork),
):
    user = await uow.user.get_by_email(payload.email)
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    token = create_access_token({"sub": str(user.id)})

    return LoginResponseSchema(
        token=token,
        user=UserOutSchema.model_validate(user),
    )


@router.get("/auth/me/", response_model=MeResponse)
async def me(user: UserOutSchema = Depends(get_current_user)):
    return MeResponse(
        user=user,
        profile=ProfileOutSchema(
            ostrovok_rating=4.8,  # TODO: достать из репо
            booking_count=25,  # TODO: считать реально
            is_secret_guest=True,  # TODO: бизнес-правила
        ),
    )
