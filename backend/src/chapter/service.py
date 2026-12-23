from typing import Any, override

from src.auth.exceptions import ForbiddenError, NotAuthenticated
from src.chapter.models import Chapter
from src.chapter.repository import ChapterRepository
from src.chapter.schemas import ChapterCreate, ChapterUpdate
from src.core.exceptions import NotFound
from src.core.service import AbstractService
from src.novel.repository import NovelRepository
from src.teams.models import TeamUserRole
from src.users.models import User, UserRoleEnum


class ChapterService(
    AbstractService[Chapter, ChapterCreate, ChapterUpdate, ChapterRepository]
):
    def __init__(
        self, repository: ChapterRepository, novel_repository: NovelRepository
    ) -> None:
        super().__init__(repository)

        self._novel_repo: NovelRepository = novel_repository

    @override
    async def create(self, data: ChapterCreate, user: User | None = None) -> Chapter:
        if not user:
            raise NotAuthenticated

        novel_instance = await self._novel_repo.get_by_id(data.novel_id)

        if novel_instance.team_id != data.team_id:
            raise ForbiddenError

        if not (
            user.role == UserRoleEnum.ADMIN
            or any(
                membership.team_id == data.team_id
                and membership.role in (TeamUserRole.CREATOR, TeamUserRole.MANAGER)
                for membership in user.memberships
            )
        ):
            raise ForbiddenError

        return await super().create(data)

    @override
    async def update(
        self, id: Any, data: ChapterUpdate, user: User | None = None
    ) -> Chapter:
        if user is None:
            raise NotAuthenticated

        instance = await self.get_by_id(id)

        if not instance:
            raise NotFound(Chapter, "id", id)

        if not (
            user.role == UserRoleEnum.ADMIN
            or any(
                membership.team_id == instance.team_id
                and membership.role in (TeamUserRole.CREATOR, TeamUserRole.MANAGER)
                for membership in user.memberships
            )
        ):
            raise ForbiddenError

        for field, value in data.model_dump(exclude_unset=True).items():
            if hasattr(instance, field):
                setattr(instance, field, value)

        return await super()._update_instance(instance, data)

    @override
    async def delete(self, id: Any, user: User | None = None) -> None:
        if user is None:
            raise NotAuthenticated

        instance = await self.get_by_id(id)

        if not (
            user.role == UserRoleEnum.ADMIN
            or any(
                membership.team_id == instance.team_id
                and membership.role in (TeamUserRole.CREATOR, TeamUserRole.MANAGER)
                for membership in user.memberships
            )
        ):
            raise ForbiddenError

        return await super().delete(id)
