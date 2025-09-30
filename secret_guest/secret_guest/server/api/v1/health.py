import logging

from fastapi import APIRouter

logger = logging.getLogger(__name__)


router = APIRouter(tags=["Health"])


@router.get("/health/")
async def health():
    return {"status": "ok"}


