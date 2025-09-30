from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Country
from secret_guest.db.repositories.base import Repository


class CountryRepository(Repository[Country]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Country, session=session)

    async def get_all(self) -> list[Country]:
        return await self._get_all()
