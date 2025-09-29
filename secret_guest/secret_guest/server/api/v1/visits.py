import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.visit import (
    VisitListSchema,
)
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Visits"])


@router.get("/visits")
async def get_visits(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> VisitListSchema:
    visits = await unit_of_work.visit.get_all()
    return VisitListSchema(visits=visits)
