from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import CriterionAnswer
from secret_guest.db.repositories.base import Repository


class CriterionAnswerRepository(Repository[CriterionAnswer]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=CriterionAnswer, session=session)

    async def get_all(self) -> list[CriterionAnswer]:
        return await self._get_all()
