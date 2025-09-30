import logging

from fastapi import APIRouter, Depends

from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Countries"])


@router.get("/countries/")
async def get_countries(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    countries = await unit_of_work.country.get_all()
    return countries
