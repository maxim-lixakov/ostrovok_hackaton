from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Promocode
from secret_guest.db.repositories.base import Repository


class PromocodeRepository(Repository[Promocode]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Promocode, session=session)

    async def get_all(self) -> list[Promocode]:
        return await self._get_all()
