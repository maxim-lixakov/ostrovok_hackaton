from sqlalchemy import Boolean, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class Criterion(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    weight: Mapped[float] = mapped_column(Float, nullable=False, default=1.0)
    scale_min: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    scale_max: Mapped[int] = mapped_column(Integer, nullable=False, default=5)
    requires_photo: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    requires_measurement: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False
    )
    measurement_unit: Mapped[str] = mapped_column(String(50), nullable=True)
    is_checklist: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    def __repr__(self) -> str:
        return (
            f"Criterion(name={self.name}, weight={self.weight}, "
            f"scale={self.scale_min}-{self.scale_max})"
        )
