import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.user import ReadUserSchema as UserSchema
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Users"])


@router.get("/profile/")
async def get_my_profile(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
    token: dict = Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"])),
):
    user = await unit_of_work.user.get_by_id(int(token["user_id"]))
    schema = UserSchema.model_validate(user)
    return schema.model_dump(by_alias=True)
