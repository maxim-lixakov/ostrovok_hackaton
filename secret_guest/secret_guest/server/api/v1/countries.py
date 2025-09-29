import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.country import CountryListSchema
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Countries"])


@router.get("/countries")
async def get_countries(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> CountryListSchema:
    countries = await unit_of_work.country.get_all()
    return CountryListSchema(countries=countries)
