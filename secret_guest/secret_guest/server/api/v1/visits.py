import logging
from datetime import date, timedelta

from fastapi import APIRouter, Depends, HTTPException

from secret_guest.schemas.v1.visit import (
    CreateVisitSchema,
    VisitDetailSchema,
)
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Visits"], dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))])


@router.get("/visits/")
async def get_visits(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
    token: dict = Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"])),
):
    visits = await unit_of_work.visit.get_user_visits(user_id=int(token["user_id"]))
    return visits


@router.get("/visits/{visit_id}/", response_model=VisitDetailSchema)
async def get_visit(
    visit_id: int,
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> VisitDetailSchema:
    visit = await unit_of_work.visit.get_by_id(visit_id)
    if not visit:
        raise HTTPException(status_code=404, detail="Visit not found")
    return VisitDetailSchema(**visit)


@router.post("/visits/")
async def post_visit(
    visit: CreateVisitSchema,
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
    token: dict = Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"])),
):
    async with unit_of_work:
        new_visit = await unit_of_work.visit._create(
            {
                "booking_id": visit.reservationId,
                "status": "completed",
            },
        )
        for field in visit.fields:
            criterion = await unit_of_work.criterion.get_by_name(field.name)
            if criterion:
                await unit_of_work.criterion_answer._create(
                    {
                        "criterion_id": criterion.id,
                        "visit_id": new_visit.id,
                        "rate": field.rating,
                        "comment": field.comment or "",
                    },
                )

        promo = await unit_of_work.promocode._create(
            {
                "code": f"SECRET2024_{new_visit.id}",
                "description": "Бонус за подробный отчет об отеле",
                "expiration_date": date.today() + timedelta(days=90),
                "discount_rate": 10,
            },
        )
        await unit_of_work.promocode.activate(promo_id=promo.id, user_id=int(token["user_id"]))

    return {"success": True, "visit_id": new_visit.id}
