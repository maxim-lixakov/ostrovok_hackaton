from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class Country(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)
    code: Mapped[str] = mapped_column(String(8), nullable=False, unique=True)

    cities = relationship(
        "City",
        back_populates="country",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return f"Country(id={self.id}, name={self.name}, code={self.code})"
