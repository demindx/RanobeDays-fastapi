from typing import Any, override

from src.auth.exceptions import ForbiddenError, NotAuthenticated
from src.core.exceptions import InvalidReference, NotFound
from src.core.service import AbstractService
from src.novel.models import Novel
from src.novel.repository import NovelRepository
from src.novel.schemas import NovelCreate, NovelUpdate
from src.teams.models import Team, TeamUserRole
from src.teams.repository import TeamRepository
from src.users.models import User, UserRoleEnum


class NovelService(AbstractService[Novel, NovelCreate, NovelUpdate, NovelRepository]):
    def __init__(self, novel_repo: NovelRepository, team_repo: TeamRepository) -> None:
        super().__init__(novel_repo)

        self._team_repo: TeamRepository = team_repo

    @override
    async def create(self, data: NovelCreate, user: User | None = None) -> Novel:
        if not user:
            raise NotAuthenticated

        if not (
            user.role == UserRoleEnum.ADMIN
            or any(
                membership.team_id == data.team_id
                and membership.role in (TeamUserRole.CREATOR, TeamUserRole.MANAGER)
                for membership in user.memberships
            )
        ):
            raise ForbiddenError

        try:
            _ = await self._team_repo.get_by_id(data.team_id)
        except NotFound:
            raise InvalidReference(Team, "team_id", data.team_id)

        return await super().create(data)

    @override
    async def update(
        self, id: Any, data: NovelUpdate, user: User | None = None
    ) -> Novel:
        if not user:
            raise NotAuthenticated

        instance = await self.get_by_id(id)

        if not instance:
            raise NotFound(Novel, "id", id)

        if not (
            user.role == UserRoleEnum.ADMIN
            or any(
                membership.team_id == instance.team_id
                and membership.role in (TeamUserRole.CREATOR, TeamUserRole.MANAGER)
                for membership in user.memberships
            )
        ):
            raise ForbiddenError

        return await super()._update_instance(instance, data)

    @override
    async def delete(self, id: Any, user: User | None = None) -> None:
        if not user:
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
