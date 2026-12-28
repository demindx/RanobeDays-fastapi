import uuid
from abc import ABC, abstractmethod
from typing import Any, override

from pydantic import BaseModel
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError, NoResultFound
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.exceptions import AlreadyExists, NotFound
from src.core.models import Base
from src.core.schemas import Pagination


class AbstractRepository[ModelType: Base[Any], UpdateSchema: BaseModel](ABC):
    model: type[ModelType]

    def __init__(self, session: AsyncSession) -> None:
        self._session: AsyncSession = session

    @property
    def session(self) -> AsyncSession:
        return self._session

    @abstractmethod
    async def get_by_id(self, id: Any) -> ModelType: ...

    @abstractmethod
    async def get_all(self, pagination: Pagination) -> list[ModelType]: ...

    @abstractmethod
    async def create(self, instance: ModelType) -> ModelType: ...

    @abstractmethod
    async def update(self, id: Any, data: UpdateSchema) -> ModelType: ...

    @abstractmethod
    async def update_instance(
        self, instance: ModelType, data: UpdateSchema
    ) -> ModelType: ...

    @abstractmethod
    async def delete(self, id: Any) -> None: ...


class PostgresRepository[ModelType: Base[Any], UpdateSchema: BaseModel](
    AbstractRepository[ModelType, UpdateSchema]
):
    @override
    async def get_by_id(self, id: int | uuid.UUID) -> ModelType:
        stmt = select(self.model).where(self.model.id == id).order_by(self.model.id)

        try:
            result = (await self.session.execute(stmt)).scalar_one()
        except NoResultFound:
            raise NotFound(self.model, self.get_by_id.__name__, id)

        return result

    @override
    async def get_all(self, pagination: Pagination) -> list[ModelType]:
        stmt = (
            select(self.model)
            .limit(pagination.limit)
            .offset(pagination.offset)
            .order_by(self.model.id)
        )

        result = (await self.session.execute(stmt)).scalars()

        return list(result)

    @override
    async def create(self, instance: ModelType) -> ModelType:
        try:
            self.session.add(instance)
            await self.session.flush()
            await self.session.refresh(instance)
        except IntegrityError as e:
            sqlstate = getattr(e.orig, "sqlstate", None)

            if sqlstate == "23505":  # unique violation
                raise AlreadyExists(self.model) from e

            raise

        return instance

    @override
    async def update(self, id: int | uuid.UUID, data: UpdateSchema) -> ModelType:
        instance = await self.get_by_id(id)

        for field, value in data.model_dump(exclude_unset=True).items():
            if hasattr(instance, field):
                setattr(instance, field, value)

        try:
            await self.session.flush()
            await self.session.refresh(instance)
        except IntegrityError as e:
            sqlstate = getattr(e.orig, "sqlstate", None)

            if sqlstate == "23505":  # unique violation
                raise AlreadyExists(self.model) from e

            raise

        return instance

    @override
    async def update_instance(
        self, instance: ModelType, data: UpdateSchema
    ) -> ModelType:
        for field, value in data.model_dump(exclude_unset=True).items():
            if hasattr(instance, field):
                setattr(instance, field, value)

        try:
            await self.session.flush()
            await self.session.refresh(instance)
        except IntegrityError as e:
            sqlstate = getattr(e.orig, "sqlstate", None)

            if sqlstate == "23505":  # unique violation
                raise AlreadyExists(self.model) from e

            raise

        return instance

    @override
    async def delete(self, id: int | uuid.UUID) -> None:
        stmt = delete(self.model).where(self.model.id == id)

        _ = await self.session.execute(stmt)
        await self.session.flush()
