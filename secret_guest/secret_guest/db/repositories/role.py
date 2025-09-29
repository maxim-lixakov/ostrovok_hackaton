from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Role
from secret_guest.db.repositories.base import Repository


class RoleRepository(Repository[Role]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Role, session=session)

    async def get_all(self) -> list[Role]:
        return await self._get_all()
