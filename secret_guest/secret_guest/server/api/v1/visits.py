import base64
import logging
from datetime import date, timedelta
from math import ceil

from fastapi import APIRouter, Depends, HTTPException

from secret_guest.schemas.v1.visit import (
    CreateVisitSchema,
    VisitDetailSchema,
)
from secret_guest.server.dependencies import Stub
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.s3_service import S3Service
from secret_guest.server.services.unit_of_work import UnitOfWork
from secret_guest.server.settings import ServerAppSettings as Settings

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
    settings: Settings = Depends(Stub(Settings)),
):
    async with unit_of_work:
        new_visit = await unit_of_work.visit._create(
            {
                "booking_id": visit.reservationId,
                "status": "completed",
            },
        )

        # Initialize S3 service
        s3_service = S3Service(settings.s3)

        for field in visit.fields:
            criterion = await unit_of_work.criterion.get_by_name(field.name)
            if criterion:
                # Create the criterion answer
                criterion_answer = await unit_of_work.criterion_answer._create(
                    {
                        "criterion_id": criterion.id,
                        "visit_id": new_visit.id,
                        "rate": field.rating,
                        "comment": field.comment or "",
                    },
                )

                # Handle photo uploads if present
                if field.photos:
                    for i, photo_base64 in enumerate(field.photos):
                        try:
                            # Decode base64 image
                            if "," in photo_base64:
                                # Remove data URL prefix if present (e.g., "data:image/jpeg;base64,")
                                photo_base64 = photo_base64.split(",")[1]

                            photo_bytes = base64.b64decode(photo_base64)

                            # Upload to S3
                            filename = f"criterion_{criterion.id}_photo_{i}.jpg"
                            s3_url = await s3_service.upload_file(
                                file_content=photo_bytes,
                                filename=filename,
                                content_type="image/jpeg",
                            )

                            # Save photo record to database
                            await unit_of_work.criterion_answer_photo._create(
                                {
                                    "criterion_answer_id": criterion_answer.id,
                                    "s3_url": s3_url,
                                }
                            )

                        except Exception as e:
                            logger.error(f"Failed to upload photo for criterion {criterion.id}: {e}")
                            # Continue processing other photos even if one fails

        booking = await unit_of_work.booking._get_by_id(visit.reservationId)
        if not booking:
            raise HTTPException(status_code=404, detail="Booking not found")

        hotel_score = await unit_of_work.hotel.get_score(booking.hotel_id)

        base_discount = 10
        max_bonus = 5
        max_score = 20
        score_factor = min(hotel_score / max_score, 1.0)
        discount_rate = ceil(base_discount + score_factor * max_bonus)

        promo = await unit_of_work.promocode._create(
            {
                "code": f"SECRET2024_{new_visit.id}",
                "description": "Бонус за подробный отчет об отеле",
                "expiration_date": date.today() + timedelta(days=90),
                "discount_rate": discount_rate,
            },
        )
        await unit_of_work.promocode.activate(promo_id=promo.id, user_id=int(token["user_id"]))

    return {"success": True, "visit_id": new_visit.id, "discount_rate": discount_rate}
