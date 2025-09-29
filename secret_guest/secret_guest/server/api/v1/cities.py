import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.city import CityListSchema
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Cities"])


@router.get("/cities")
async def get_cities(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> CityListSchema:
    cities = await unit_of_work.city.get_all()
    return CityListSchema(cities=cities)
