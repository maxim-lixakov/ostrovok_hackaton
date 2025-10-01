from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Criterion
from secret_guest.db.repositories.base import Repository


class CriterionRepository(Repository[Criterion]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Criterion, session=session)

    async def get_all(self) -> list[Criterion]:
        return await self._get_all()

    async def get_by_name(self, name: str) -> Criterion | None:
        result = await self._session.scalars(
            select(self._model).where(self._model.name == name),
        )
        return result.first()
