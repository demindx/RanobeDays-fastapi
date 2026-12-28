from fastapi import APIRouter

from src.auth.dependencies import CurrentUser
from src.core.dependencies import PaginationDep
from src.core.schemas import GenericPaginationResponse, GenericResponse
from src.novel.schemas import NovelResponse
from src.teams.dependencies import TeamServiceDep
from src.teams.schemas import (
    TeamAddUser,
    TeamCreate,
    TeamResponse,
    TeamUpdate,
    TeamUsersResponse,
)

router = APIRouter(prefix="/teams", tags=["teams"])


@router.post("/")
async def create_team_handler(
    user: CurrentUser, service: TeamServiceDep, data: TeamCreate
) -> GenericResponse[TeamResponse]:
    team = await service.create(data, user)

    team = TeamResponse.model_validate(team)

    return GenericResponse[TeamResponse](data=team)


@router.get("/")
async def get_teams_handler(
    service: TeamServiceDep, pagination: PaginationDep
) -> GenericPaginationResponse[TeamResponse]:
    teams = await service.get_all(pagination)

    teams = [TeamResponse.model_validate(team) for team in teams]

    return GenericPaginationResponse[TeamResponse](
        offset=pagination.offset, limit=pagination.limit, data=teams
    )


@router.get("/{id}")
async def get_team(service: TeamServiceDep, id: int) -> GenericResponse[TeamResponse]:
    team = await service.get_by_id(id)

    team = TeamResponse.model_validate(team)

    return GenericResponse[TeamResponse](data=team)


@router.patch("/{id}")
async def update_team_handler(
    user: CurrentUser, service: TeamServiceDep, data: TeamUpdate, id: int
) -> GenericResponse[TeamResponse]:
    team = await service.update(id, data, user)

    team = TeamResponse.model_validate(team)

    return GenericResponse[TeamResponse](data=team)


@router.delete("/{id}")
async def delete_team_handler(
    user: CurrentUser, service: TeamServiceDep, id: int
) -> None:
    await service.delete(id, user)


@router.get("/{id}/users")
async def get_team_users(
    service: TeamServiceDep, id: int, pagination: PaginationDep
) -> GenericPaginationResponse[TeamUsersResponse]:
    team_users = await service.get_users(id, pagination)

    data = [TeamUsersResponse.model_validate(item) for item in team_users]

    return GenericPaginationResponse[TeamUsersResponse](
        data=data, limit=pagination.limit, offset=pagination.offset
    )


@router.patch("/{id}/users")
async def add_user_to_team_handler(
    user: CurrentUser, service: TeamServiceDep, id: int, data: TeamAddUser
) -> GenericResponse[None]:
    await service.add_user(id, user, data)

    return GenericResponse[None]()


@router.delete("/{id}/users/{user_id}")
async def remove_user_from_team(
    user: CurrentUser, service: TeamServiceDep, id: int, user_id: int
):
    await service.remove_user(id, user, user_id)

    return GenericResponse[None]()


@router.get("/{id}/novels")
async def get_novels(
    service: TeamServiceDep, id: int, pagination: PaginationDep
) -> GenericPaginationResponse[NovelResponse]:
    novels = await service.get_novels(id, pagination)

    novels = [NovelResponse.model_validate(novel) for novel in novels]

    return GenericPaginationResponse[NovelResponse](
        data=novels, limit=pagination.limit, offset=pagination.offset
    )
