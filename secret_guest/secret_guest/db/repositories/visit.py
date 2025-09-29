from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Visit
from secret_guest.db.repositories.base import Repository


class VisitRepository(Repository[Visit]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Visit, session=session)

    async def get_all(self) -> list[Visit]:
        return await self._get_all()
