import logging

from fastapi import APIRouter, Depends, Query

from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Cities"], dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))])


@router.get("/cities/")
async def get_cities(
    country_id: int | None = Query(default=None, alias="country_id"),
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    cities = await unit_of_work.city.get_all()
    if country_id is not None:
        cities = [c for c in cities if getattr(c, "country_id", None) == country_id]
    return cities
