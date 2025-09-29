from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Booking
from secret_guest.db.repositories.base import Repository
from secret_guest.exceptions.base import (
    NotFoundError,
)


class BookingRepository(Repository[Booking]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Booking, session=session)

    async def get_all(self) -> list[Booking]:
        return await self._get_all()

    async def get_by_id(self, booking_id: int, **kwargs: Any) -> Booking:
        booking = await self._get_by_id(id=booking_id, **kwargs)
        if booking is None:
            raise NotFoundError("Booking not found")

        return booking
