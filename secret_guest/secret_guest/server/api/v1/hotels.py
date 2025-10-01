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
    page: int = Query(1),
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    hotels = await unit_of_work.hotel.get_all(city)

    hotels_per_page = 5
    start_index = (page - 1) * hotels_per_page
    end_index = start_index + hotels_per_page
    page_hotels = hotels[start_index:end_index]

    # Normalize to plain dicts with expected field names
    normalized_hotels: list[dict] = []
    for h in page_hotels:
        try:
            schema = ReadHotelSchema.model_validate(h)
            normalized_hotels.append(schema.model_dump(by_alias=True))
        except Exception:
            # Fallback: if already a dict-like
            if isinstance(h, dict):
                normalized_hotels.append(h)
            else:
                # Last resort: use repr to avoid crashing
                normalized_hotels.append({"id": getattr(h, "id", None)})

    has_more = end_index < len(hotels)
    total_pages = (len(hotels) + hotels_per_page - 1) // hotels_per_page if hotels else 0

    return {
        "hotels": normalized_hotels,
        "hasMore": has_more,
        "page": page,
        "totalPages": total_pages,
    }
