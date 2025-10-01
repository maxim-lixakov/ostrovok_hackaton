from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Promocode, PromocodeActivation
from secret_guest.db.repositories.base import Repository


class PromocodeRepository(Repository[Promocode]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(model=Promocode, session=session)

    async def get_all(self) -> list[Promocode]:
        return await self._get_all()

    async def get_user_promocodes(self, user_id: int) -> list[Promocode]:
        result = await self._session.scalars(
            select(Promocode)
            .join(PromocodeActivation, Promocode.id == PromocodeActivation.promocode_id)
            .where(PromocodeActivation.user_id == user_id)
            .order_by(Promocode.expiration_date),
        )
        return result.all()

    async def activate(self, promo_id: int, user_id: int) -> PromocodeActivation:
        activation = PromocodeActivation(promocode_id=promo_id, user_id=user_id)
        self._session.add(activation)
        await self._session.flush()
        return activation
