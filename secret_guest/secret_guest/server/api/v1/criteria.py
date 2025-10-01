import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.criterion import (
    CriteriaListSchema,
)
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Criteria"], dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))])


@router.get("/criteria")
async def get_criteria(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> CriteriaListSchema:
    criteria = await unit_of_work.criterion.get_all()
    return CriteriaListSchema(criteria=criteria)
