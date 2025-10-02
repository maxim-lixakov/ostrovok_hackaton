from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models.criterion_answer import CriterionAnswerPhoto
from secret_guest.db.repositories.base import Repository


class CriterionAnswerPhotoRepository(Repository[CriterionAnswerPhoto]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=CriterionAnswerPhoto, session=session)

    async def get_all(self) -> list[CriterionAnswerPhoto]:
        return await self._get_all()
