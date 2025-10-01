import logging

from fastapi import APIRouter, Depends

from secret_guest.schemas.v1.criterion_answer import (
    CriterionAnswerListSchema,
)
from secret_guest.server.middlewares.auth import RoleJWTBearer
from secret_guest.server.services.unit_of_work import UnitOfWork

logger = logging.getLogger(__name__)


router = APIRouter(
    tags=["CriteriaAnswers"],
    dependencies=[Depends(RoleJWTBearer(allowed_roles=["manager", "secret_guest"]))],
)


@router.get("/criteria-answers")
async def get_criteria_answers(
    unit_of_work: UnitOfWork = Depends(UnitOfWork),
) -> CriterionAnswerListSchema:
    criteria_answers = await unit_of_work.criterion_answer.get_all()
    return CriterionAnswerListSchema(criteria_answers=criteria_answers)
