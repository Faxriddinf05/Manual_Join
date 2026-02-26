import datetime

from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base


class Author(Base):
    __tablename__ = "author"
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(nullable=False)
    birth_date: Mapped[datetime.date] = mapped_column(nullable=False)