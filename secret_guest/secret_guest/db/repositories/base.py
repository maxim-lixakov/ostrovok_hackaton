from abc import ABC
from typing import Any, Generic, TypeVar

from sqlalchemy import delete, insert, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from secret_guest.db.models import Base

Model = TypeVar("Model", bound=Base)


class Repository(Generic[Model], ABC):
    def __init__(self, model: type[Model], session: AsyncSession):
        self._model = model
        self._session = session

    async def _get_all(self):
        result = await self._session.scalars(
            select(self._model).order_by(self._model.id),
        )
        return result.all()

    async def _get_by_id(self, id: int | str, **kwargs: Any) -> Model | None:
        return await self._session.get(self._model, id)

    async def _create(self, data: dict) -> Model:
        query = insert(self._model).values(**data).returning(self._model)
        result = await self._session.scalars(query)
        await self._session.flush()
        return result.one()

    async def _update(self, *args: Any, **kwargs: Any) -> Model:
        query = update(self._model).where(*args).values(**kwargs).returning(self._model)
        result = await self._session.scalars(query)
        await self._session.flush()
        return result.one()

    async def _delete(self, id: int | str) -> Model:
        query = delete(self._model).filter_by(id=id).returning(self._model)
        result = await self._session.scalars(query)
        await self._session.flush()
        return result.one()
