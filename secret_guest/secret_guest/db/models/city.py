from sqlalchemy import ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class City(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False)
    country_id: Mapped[int] = mapped_column(
        ForeignKey("country.id", ondelete="CASCADE"),
        nullable=False,
    )

    country = relationship("Country", back_populates="cities")
    hotels = relationship("Hotel", back_populates="city", cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint("name", "country_id", name="uq_city_name_country"),
    )

    def __repr__(self) -> str:
        return f"City(id={self.id}, name={self.name}, country_id={self.country_id})"
