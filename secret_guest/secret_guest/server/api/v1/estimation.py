import logging

from fastapi import APIRouter
from pydantic import BaseModel

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Estimation"])


class EstimationSubmitPayload(BaseModel):
    reservationId: int
    fields: list[dict]
    finalRecommendation: str | None = None
    finalComment: str | None = None


@router.post("/estimation/submit/")
async def submit_estimation(payload: EstimationSubmitPayload):
    promocode = f"SECRET2024_1_{payload.reservationId}"
    return {
        "success": True,
        "message": "Оценка успешно сохранена",
        "estimationId": f"EST_{payload.reservationId}_1",
        "reservationId": payload.reservationId,
        "submittedAt": "2024-10-15T16:30:00Z",
        "promocode": promocode,
    }


