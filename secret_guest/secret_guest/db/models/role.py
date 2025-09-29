from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class Role(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)

    def __repr__(self) -> str:
        return f"Role(name={self.name})"
