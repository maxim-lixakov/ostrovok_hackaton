from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from secret_guest.db.models import Booking, City, Hotel, Visit
from secret_guest.db.repositories.base import Repository


class HotelRepository(Repository[Hotel]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Hotel, session=session)

    async def _score_expr(self, hotel_id_col=None):
        if hotel_id_col is None:
            hotel_id_col = Hotel.id

        visit_count_subq = (
            select(func.count(Visit.id))
            .join(Booking, Booking.id == Visit.booking_id)
            .where(Booking.hotel_id == hotel_id_col)
            .scalar_subquery()
        )
        return visit_count_subq * 0.7 + func.coalesce(Hotel.rating, 0) * 0.3

    async def get_score(self, hotel_id: int) -> float:
        score_query = select(await self._score_expr()).where(Hotel.id == hotel_id)
        score = await self._session.scalar(score_query)
        return float(score)

    async def get_paginated(
        self,
        city: str | None = None,
        limit: int = 5,
        offset: int = 0,
    ) -> tuple[list[Hotel], int]:
        score = await self._score_expr(hotel_id_col=Hotel.id)
        query = select(Hotel).options(selectinload(Hotel.city).selectinload(City.country)).order_by(score.asc())
        count_query = select(func.count()).select_from(Hotel)
        if city:
            query = query.join(Hotel.city).where(City.name == city)
            count_query = count_query.join(Hotel.city).where(City.name == city)

        total_count = await self._session.scalar(count_query)
        query = query.offset(offset).limit(limit)
        result = await self._session.scalars(query)
        hotels = result.all()
        return hotels, total_count
