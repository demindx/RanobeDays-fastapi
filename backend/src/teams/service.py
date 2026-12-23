from typing import override

from src.auth.exceptions import ForbiddenError, NotAuthenticated
from src.core.exceptions import InvalidReference, NotFound
from src.core.schemas import Pagination
from src.core.service import AbstractService
from src.novel.models import Novel
from src.teams.models import Team, TeamUserRole, TeamUsers
from src.teams.repository import TeamRepository
from src.teams.schemas import TeamAddUser, TeamCreate, TeamUpdate
from src.users.models import User
from src.users.repository import UserRepository


class TeamService(AbstractService[Team, TeamCreate, TeamUpdate, TeamRepository]):
    def __init__(self, team_repo: TeamRepository, user_repo: UserRepository) -> None:
        super().__init__(team_repo)

        self._user_repo: UserRepository = user_repo

    async def get_by_creator_id(self, id: int, pagiantion: Pagination) -> list[Team]:
        return await self.repo.get_by_creator_id(id, pagiantion)

    async def get_user_teams(self, id: int, pagiantion: Pagination) -> list[Team]:
        return await self.repo.get_user_teams(id, pagiantion)

    async def get_users(self, id: int, pagination: Pagination) -> list[TeamUsers]:
        return await self.repo.get_team_users(id, pagination)

    async def add_user(self, id: int, user: User, data: TeamAddUser):
        creator_id = await self.repo.get_creator_id(id)

        if user.id != creator_id:
            raise ForbiddenError

        await self.repo.add_user(id, data)

    async def remove_user(self, id: int, user: User, user_id: int) -> None:
        creator_id = await self.repo.get_creator_id(id)

        if user.id != creator_id:
            raise ForbiddenError

        await self.repo.remove_user(id, user_id)

    async def get_novels(self, id: int, pagination: Pagination) -> list[Novel]:
        return await self.repo.get_novels(id, pagination)

    @override
    async def create(self, data: TeamCreate, user: User | None = None) -> Team:
        if not user:
            raise NotAuthenticated

        if user.id != data.creator_id:
            raise ValueError("User id does not match creator id")

        team = await super().create(data)

        team_add_user = TeamAddUser(role=TeamUserRole.CREATOR, user_id=user.id)

        await self.repo.add_user(team.id, team_add_user)

        return team

    @override
    async def update(self, id: int, data: TeamUpdate, user: User | None = None) -> Team:
        if not user:
            raise NotAuthenticated

        creator_id = await self.repo.get_creator_id(id)

        if user.id != creator_id:
            raise ForbiddenError

        return await super().update(id, data)

    @override
    async def delete(self, id: int, user: User | None = None) -> None:
        if not user:
            raise NotAuthenticated

        creator_id = await self.repo.get_creator_id(id)

        if user.id != creator_id:
            raise ForbiddenError

        return await super().delete(id)
