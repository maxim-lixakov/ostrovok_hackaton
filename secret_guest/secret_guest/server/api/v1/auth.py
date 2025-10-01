import logging
from typing import Annotated

import bcrypt
from async_fastapi_jwt_auth import AuthJWT
from fastapi import APIRouter, Depends, HTTPException, status

from secret_guest.schemas.v1.auth import (
    TokenSchema,
    UserLoginSchema,
)
from secret_guest.server.dependencies.stub import Stub
from secret_guest.server.services.unit_of_work import UnitOfWork
from secret_guest.server.settings import ServerAppSettings as Settings

logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post(
    "/login",
    response_model=TokenSchema,
    status_code=status.HTTP_200_OK,
)
async def login(
    settings: Annotated[Settings, Depends(Stub(Settings))],
    user_data: UserLoginSchema,
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
    auth: AuthJWT = Depends(),
) -> TokenSchema:
    async with unit_of_work:
        user = await unit_of_work.user.get_by_email(user_data.email)

    if not user or not bcrypt.checkpw(user_data.password.encode(), user.password_hash.encode()):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Wrong email or password",
        )

    _, user_role = await unit_of_work.user.get_with_role_by_id(user.id)
    if not user_role:
        raise HTTPException(status_code=403, detail="User has no role")

    access_token = await auth.create_access_token(
        subject=str(user.id),
        expires_time=settings.auth.authjwt_access_token_expires,
        user_claims={"role": user_role},
    )
    return TokenSchema(
        access_token=access_token,
        token_type="bearer",
        expires_in=settings.auth.authjwt_access_token_expires,
    )
