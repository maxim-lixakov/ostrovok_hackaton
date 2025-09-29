from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import City, Country, Hotel
from secret_guest.db.repositories.base import Repository


class HotelRepository(Repository[Hotel]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Hotel, session=session)

    async def get_all(self, city: str | None = None) -> list[Hotel]:
        stmt = (
            select(
                Hotel.id,
                Hotel.name,
                Hotel.rating,
                Hotel.url,
                City.name.label("city"),
                Country.name.label("country"),
            )
            .join(Hotel.city)
            .join(City.country)
        )

        if city:
            stmt = stmt.where(City.name == city)

        result = await self._session.execute(stmt)
        return result.all()
