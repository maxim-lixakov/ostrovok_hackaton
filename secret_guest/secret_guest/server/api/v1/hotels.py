import logging

from fastapi import APIRouter, Depends, Query

from secret_guest.schemas.v1.hotel import HotelListSchema
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Hotels"])


@router.get("/hotels")
async def get_hotels(
    city: str | None = Query(None),
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> HotelListSchema:
    hotels = await unit_of_work.hotel.get_all(city)
    return HotelListSchema(hotels=hotels)
