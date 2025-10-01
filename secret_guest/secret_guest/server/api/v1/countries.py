import logging

from fastapi import APIRouter, Depends

from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Countries"], dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))])


@router.get("/countries/")
async def get_countries(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    countries = await unit_of_work.country.get_all()
    return countries
