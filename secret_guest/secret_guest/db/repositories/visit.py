from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from secret_guest.db.models import Booking, City, Hotel, Visit
from secret_guest.db.models.criterion_answer import CriterionAnswer
from secret_guest.db.repositories.base import Repository


class VisitRepository(Repository[Visit]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Visit, session=session)

    async def get_all(self) -> list[dict]:
        stmt = select(Visit).options(
            joinedload(Visit.booking)
            .joinedload(Booking.hotel)
            .joinedload(Hotel.city)
            .joinedload(City.country),
        )
        result = await self._session.execute(stmt)
        visits = result.scalars().all()

        formatted = []
        for v in visits:
            hotel = v.booking.hotel
            city = hotel.city
            country = city.country
            formatted.append(
                {
                    "id": v.id,
                    "hotelName": hotel.name,
                    "hotelLocation": f"{city.name}, {country.name}",
                    "checkInDate": v.booking.since.strftime("%d.%m.%Y"),
                    "checkOutDate": v.booking.until.strftime("%d.%m.%Y"),
                    "averageRating": float(hotel.rating) if hotel.rating else None,
                    "status": "completed",
                    "estimationUrl": f"/estimation/{v.id}",
                },
            )
        return formatted

    async def get_by_id(self, visit_id: int) -> dict:
        stmt = (
            select(Visit)
            .where(Visit.id == visit_id)
            .options(
                joinedload(Visit.booking)
                .joinedload(Booking.hotel)
                .joinedload(Hotel.city)
                .joinedload(City.country),
                joinedload(Visit.criteria_answers).joinedload(CriterionAnswer.photos),
            )
        )
        result = await self._session.execute(stmt)
        visit: Visit | None = result.scalars().first()
        if not visit:
            return None

        booking = visit.booking
        hotel = booking.hotel
        city = hotel.city
        country = city.country

        fields = []
        for answer in visit.criteria_answers:
            fields.append(
                {
                    "id": f"criterion_{answer.criterion_id}",
                    "name": "Соответствие фото и описания",
                    "rating": answer.rate or 0,
                    "comment": answer.comment,
                    "additionalInfo": "Фото приложены",
                },
            )

        return {
            "id": visit.id,
            "hotelName": hotel.name,
            "hotelLocation": f"{city.name}, {country.name}",
            "checkInDate": booking.since.strftime("%d.%m.%Y"),
            "checkOutDate": booking.until.strftime("%d.%m.%Y"),
            "averageRating": float(hotel.rating) if hotel.rating else None,
            "fields": fields,
            "finalComment": (
                "В целом отель хороший, но есть несколько моментов для улучшения. "
                "Персонал отличный, номера чистые, но техническое состояние можно "
                "улучшить. Рекомендую для деловых поездок."
            ),
            "recommendation": "approved",
        }
