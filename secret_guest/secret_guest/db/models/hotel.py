from sqlalchemy import ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class Hotel(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)
    rating: Mapped[float] = mapped_column(Numeric(4, 2))
    url: Mapped[str] = mapped_column(String(255), nullable=False)

    city_id: Mapped[int] = mapped_column(
        ForeignKey("city.id", ondelete="CASCADE"),
        nullable=False,
    )
    city = relationship("City", back_populates="hotels")

    def __repr__(self) -> str:
        return (
            f"Hotel(name={self.name}, country={self.country}, "
            f"city={self.city}, rating={self.rating}, url={self.url})"
        )
