from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.repositories import (
    BookingRepository,
    CityRepository,
    CountryRepository,
    CriterionAnswerPhotoRepository,
    CriterionAnswerRepository,
    CriterionRepository,
    HotelRepository,
    PromocodeRepository,
    RoleRepository,
    UserRepository,
    VisitRepository,
)
from secret_guest.server.dependencies import Stub
from secret_guest.server.settings import ServerAppSettings as Settings


class UnitOfWork:
    def __init__(
        self,
        settings: Annotated[Settings, Depends(Stub(Settings))],
        session: Annotated[AsyncSession, Depends(Stub(AsyncSession))],
    ):
        self._session = session
        self.booking = BookingRepository(session=session)
        self.city = CityRepository(session=session)
        self.country = CountryRepository(session=session)
        self.criterion = CriterionRepository(session=session)
        self.hotel = HotelRepository(session=session)
        self.promocode = PromocodeRepository(session=session)
        self.criterion_answer = CriterionAnswerRepository(session=session)
        self.criterion_answer_photo = CriterionAnswerPhotoRepository(session=session)
        self.role = RoleRepository(session=session)
        self.visit = VisitRepository(session=session)
        self.user = UserRepository(session=session)

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if exc_type:
            await self._session.rollback()
        else:
            await self._session.commit()
