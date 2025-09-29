from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import User
from secret_guest.db.repositories.base import Repository


class UserRepository(Repository[User]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=User, session=session)
