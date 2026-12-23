from fastapi import APIRouter

from src.auth.dependencies import CurrentUser
from src.chapter.dependencies import ChapterServiceDep
from src.chapter.schemas import ChapterCreate, ChapterResponse, ChapterUpdate
from src.config import config
from src.core.dependencies import PaginationDep
from src.core.schemas import GenericPaginationResponse, GenericResponse

router = APIRouter(prefix="/chapter", tags=["chapter"])


@router.get("/")
async def get_chapters(
    service: ChapterServiceDep, pagination: PaginationDep
) -> GenericPaginationResponse[ChapterResponse]:
    """
    Returns list of all chapters
    """
    chapters = await service.get_all(pagination)

    chapters = [ChapterResponse.model_validate(chapter) for chapter in chapters]

    return GenericPaginationResponse[ChapterResponse](
        data=chapters, limit=pagination.limit, offset=pagination.offset
    )


@router.post("/")
async def create_chapter(
    user: CurrentUser,
    data: ChapterCreate,
    service: ChapterServiceDep,
) -> GenericResponse[ChapterResponse]:
    """
    Creating chapter
    """
    chapter = await service.create(data, user)

    chapter = ChapterResponse.model_validate(chapter)

    return GenericResponse[ChapterResponse](data=chapter)


@router.get("/{id}")
async def get_chapter(
    id: int, service: ChapterServiceDep
) -> GenericResponse[ChapterResponse]:
    """Get chapter by id"""
    chapter = await service.get_by_id(id)

    chapter = ChapterResponse.model_validate(chapter)

    return GenericResponse[ChapterResponse](data=chapter)


@router.patch("/{id}")
async def update_chapter(
    id: int, user: CurrentUser, data: ChapterUpdate, service: ChapterServiceDep
) -> GenericResponse[ChapterResponse]:
    """Updates chapter"""
    chapter = await service.update(id, data, user)

    chapter = ChapterResponse.model_validate(chapter)

    return GenericResponse[ChapterResponse](data=chapter)


@router.delete("/{id}")
async def delete_chapter(id: int, user: CurrentUser, service: ChapterServiceDep):
    """
    Deleting chapter
    """

    await service.delete(id, user)


# TODO: make get all novel chapters
