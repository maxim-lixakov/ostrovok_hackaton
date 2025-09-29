import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.promocode import PromocodeListSchema
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Promocodes"])


@router.get("/promocodes")
async def get_promocodes(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> PromocodeListSchema:
    promocodes = await unit_of_work.promocode.get_all()
    return PromocodeListSchema(promocodes=promocodes)
