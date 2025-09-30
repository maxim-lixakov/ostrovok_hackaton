import logging
from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from secret_guest.schemas.v1.visit import (
    VisitDetailSchema,
    VisitFieldSchema,
)
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Visits"])


@router.get("/visits/")
async def get_visits(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    visits = await unit_of_work.visit.get_all()
    return visits


@router.get("/estimation/{visit_id}/", response_model=VisitDetailSchema)
async def get_visit(
    visit_id: int,
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> VisitDetailSchema:
    visit = await unit_of_work.visit.get_by_id(visit_id)
    if not visit:
        raise HTTPException(status_code=404, detail="Visit not found")
    return VisitDetailSchema(**visit)


class PostVisitSchema(BaseModel):
    id: int
    fields: list[VisitFieldSchema]
    finalRecommendation: str | None = None
    finalComment: str | None = None


@router.post("/visits/")
async def post_visit(
    payload: PostVisitSchema,
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
):
    # Create criterion answers for each field; allow rate to be None
    for field in payload.fields:
        # Expect ids like "criterion_{id}"; fallback to 0
        try:
            criterion_id = int(str(field.id).split("_")[-1])
        except Exception:
            criterion_id = 0

        await unit_of_work.criterion_answer._create(  # type: ignore[attr-defined]
            {
                "criterion_id": criterion_id,
                "visit_id": payload.id,
                "rate": field.rating,
                "comment": field.comment or "",
            },
        )

    # Generate and save promocode on backend
    code = f"SECRET2024_{payload.id}"
    expires = date.today() + timedelta(days=90)
    await unit_of_work.promocode._create(  # type: ignore[attr-defined]
        {
            "code": code,
            "description": "Бонус за качественный отзыв об отеле",
            "expiration_date": expires,
            "discount_rate": 10,
        },
    )

    return {"success": True}
