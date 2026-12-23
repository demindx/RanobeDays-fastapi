from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.core.models import Base, BaseTimestamps

if TYPE_CHECKING:
    from src.chapter.schemas import ChapterCreate  # noqa: F401
    from src.novel.models import Novel


class Chapter(Base["ChapterCreate"], BaseTimestamps):
    __tablename__: str = "chapters"

    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)

    title: Mapped[str] = mapped_column(String(100))
    number: Mapped[int] = mapped_column(nullable=False)
    content: Mapped[str] = mapped_column(Text())

    is_published: Mapped[bool] = mapped_column(default=False)

    novel_id: Mapped[int] = mapped_column(ForeignKey("novels.id"))
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
