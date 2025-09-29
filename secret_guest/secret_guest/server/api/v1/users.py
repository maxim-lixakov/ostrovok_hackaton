import logging

from fastapi import APIRouter, Depends, Query

from secret_guest.schemas.v1.user import ReadUserSchema as UserSchema
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Users"])


@router.get("/profile")
async def get_my_profile(
    user_id: int = Query(),
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> UserSchema:
    user = await unit_of_work.user.get_by_id(user_id)
    return UserSchema.model_validate(user)
