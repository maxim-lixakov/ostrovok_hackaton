import logging

from fastapi import APIRouter, Depends, HTTPException

from secret_guest.schemas.v1.visit import (
    VisitDetailSchema,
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


@router.get("/estimation/{visit_id}", response_model=VisitDetailSchema)
async def get_visit(
    visit_id: int,
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> VisitDetailSchema:
    visit = await unit_of_work.visit.get_by_id(visit_id)
    if not visit:
        raise HTTPException(status_code=404, detail="Visit not found")
    return VisitDetailSchema(**visit)
