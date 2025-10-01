import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.promocode import ReadPromocodeSchema
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Promocodes"])


@router.get("/promocodes/")
async def get_promocodes(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
    token: dict = Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"])),
):
    promocodes = await unit_of_work.promocode.get_user_promocodes(user_id=int(token["user_id"]))
    return [ReadPromocodeSchema.model_validate(p) for p in promocodes]
