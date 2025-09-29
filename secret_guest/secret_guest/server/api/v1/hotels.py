import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.hotel import HotelListSchema
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Hotels"])


@router.get("/hotels")
async def get_hotels(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> HotelListSchema:
    hotels = await unit_of_work.hotel.get_all()
    return HotelListSchema(hotels=hotels)
