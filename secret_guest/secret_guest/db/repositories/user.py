from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Role, User, UserRole
from secret_guest.db.repositories.base import Repository
from secret_guest.exceptions.base import NotFoundError


class UserRepository(Repository[User]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=User, session=session)

    async def get_by_id(self, user_id: int) -> User:
        stmt = select(
            User.id,
            User.first_name,
            User.last_name,
            User.email,
            User.phone,
            User.dob,
            User.created_at,
        ).where(User.id == user_id)

        result = await self._session.execute(stmt)
        user = result.first()
        if not user:
            raise NotFoundError("User not found")

        return user

    async def get_by_email(self, email: str) -> User | None:
        stmt = select(User).where(User.email == email)
        result = await self._session.scalars(stmt)
        return result.first()

    async def get_with_role_by_id(self, user_id: int) -> tuple[User, str]:
        stmt = (
            select(User, Role.name)
            .join(UserRole, User.id == UserRole.user_id)
            .join(Role, UserRole.role_id == Role.id)
            .where(User.id == user_id)
        )
        result = await self._session.execute(stmt)
        row = result.first()
        if not row:
            raise NotFoundError("User not found")
        return row
