from fastapi import APIRouter

from src.auth.dependencies import CurrentUser
from src.core.dependencies import PaginationDep
from src.core.schemas import GenericPaginationResponse, GenericResponse
from src.novel.dependencies import NovelServiceDep
from src.novel.schemas import NovelCreate, NovelResponse, NovelUpdate

router = APIRouter(prefix="/novel", tags=["novel"])


@router.get("/")
async def get_novels(
    service: NovelServiceDep, pagination: PaginationDep
) -> GenericPaginationResponse[NovelResponse]:
    novels = await service.get_all(pagination)

    novels = [NovelResponse.model_validate(novel) for novel in novels]

    return GenericPaginationResponse[NovelResponse](
        data=novels, limit=pagination.limit, offset=pagination.offset
    )


@router.get("/{id}")
async def get_novel(
    id: int, service: NovelServiceDep
) -> GenericResponse[NovelResponse]:
    novel = await service.get_by_id(id)

    return GenericResponse[NovelResponse](data=NovelResponse.model_validate(novel))


@router.post("/")
async def create_novel(
    service: NovelServiceDep, user: CurrentUser, data: NovelCreate
) -> GenericResponse[NovelResponse]:
    novel = await service.create(data, user)

    return GenericResponse[NovelResponse](data=NovelResponse.model_validate(novel))


@router.patch("/{id}")
async def update_novel(
    id: int, user: CurrentUser, data: NovelUpdate, service: NovelServiceDep
) -> GenericResponse[NovelResponse]:
    novel = await service.update(id, data, user)

    return GenericResponse[NovelResponse](data=NovelResponse.model_validate(novel))


@router.delete("/{id}")
async def delete_novel(id: int, user: CurrentUser, service: NovelServiceDep) -> None:
    await service.delete(id, user)
