from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import City
from secret_guest.db.repositories.base import Repository


class CityRepository(Repository[City]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=City, session=session)

    async def get_all(self) -> list[City]:
        return await self._get_all()
