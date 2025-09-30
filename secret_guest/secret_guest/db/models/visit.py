from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class Visit(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    booking_id: Mapped[int] = mapped_column(ForeignKey("booking.id"), nullable=False)
    status: Mapped[str] = mapped_column(String(32), nullable=False)

    booking = relationship("Booking")
    criteria_answers = relationship(
        "CriterionAnswer",
        back_populates="visit",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            f"Visit(id={self.id}, booking_id={self.booking_id}, status={self.status})"
        )
