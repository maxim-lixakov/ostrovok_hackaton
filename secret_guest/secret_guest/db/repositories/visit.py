from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from secret_guest.db.models import Booking, City, Hotel, Visit
from secret_guest.db.models.criterion_answer import CriterionAnswer
from secret_guest.db.repositories.base import Repository


class VisitRepository(Repository[Visit]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Visit, session=session)

    async def get_user_visits(self, user_id: int) -> list[dict]:
        stmt = (
            select(Visit)
            .join(Booking)
            .where(Booking.user_id == user_id)
            .options(
                joinedload(Visit.booking).joinedload(Booking.hotel).joinedload(Hotel.city).joinedload(City.country),
            )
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
                    "estimationUrl": f"/visits/{v.id}",
                },
            )
        return formatted

    async def get_by_id(self, visit_id: int) -> dict:
        stmt = (
            select(Visit)
            .where(Visit.id == visit_id)
            .options(
                joinedload(Visit.booking).joinedload(Booking.hotel).joinedload(Hotel.city).joinedload(City.country),
                joinedload(Visit.criteria_answers).joinedload(CriterionAnswer.criterion),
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
        rates = []
        for answer in visit.criteria_answers:
            ans_rate = answer.rate
            fields.append(
                {
                    "id": str(answer.criterion_id),
                    "name": answer.criterion.name,
                    "rating": ans_rate,
                    "comment": answer.comment,
                },
            )
            if ans_rate is not None:
                rates.append(ans_rate)

        rating = sum(rates) / len(rates) if rates else 0
        recommendation = "not_recommended"
        if rating > 4.5:
            recommendation = "approved"
        elif 3 < rating <= 4.5:
            recommendation = "needs_improvement"

        return {
            "id": visit.id,
            "hotelName": hotel.name,
            "hotelLocation": f"{city.name}, {country.name}",
            "checkInDate": booking.since.strftime("%d.%m.%Y"),
            "checkOutDate": booking.until.strftime("%d.%m.%Y"),
            "averageRating": round(rating, 2),
            "fields": fields,
            "recommendation": recommendation,
        }
