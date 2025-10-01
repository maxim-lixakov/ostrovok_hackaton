import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.role import (
    RoleListSchema,
)
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Roles"], dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))])


@router.get("/roles")
async def get_roles(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> RoleListSchema:
    roles = await unit_of_work.role.get_all()
    return RoleListSchema(roles=roles)
