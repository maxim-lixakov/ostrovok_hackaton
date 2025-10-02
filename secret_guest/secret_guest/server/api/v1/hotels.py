import logging

from fastapi import APIRouter, Depends, Query

from secret_guest.schemas.v1.hotel import ReadHotelSchema
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Hotels"], dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))])


@router.get("/hotels/")
async def get_hotels(
    city: str | None = Query(None),
    page: int = Query(1, ge=1),
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    hotels_per_page = 5
    offset = (page - 1) * hotels_per_page

    hotels, total_count = await unit_of_work.hotel.get_paginated(city, limit=hotels_per_page, offset=offset)

    normalized_hotels = [
        ReadHotelSchema.model_validate(
            {
                "id": h.id,
                "name": h.name,
                "rating": float(h.rating) if h.rating else None,
                "url": h.url,
                "city": h.city.name if h.city else None,
                "country": h.city.country.name if h.city and h.city.country else None,
            },
        ).model_dump(by_alias=True)
        for h in hotels
    ]

    total_pages = (total_count + hotels_per_page - 1) // hotels_per_page
    has_more = page < total_pages

    return {
        "hotels": normalized_hotels,
        "hasMore": has_more,
        "page": page,
        "totalPages": total_pages,
    }
