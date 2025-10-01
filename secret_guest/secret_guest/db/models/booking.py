from datetime import date

from sqlalchemy import Date, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class Booking(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"), nullable=False)
    hotel_id: Mapped[int] = mapped_column(ForeignKey("hotel.id"), nullable=False)
    since: Mapped[date] = mapped_column(Date, nullable=False)
    until: Mapped[date] = mapped_column(Date, nullable=False)
    code: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    status: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        server_default="pending",
    )

    hotel = relationship("Hotel")
    user = relationship("User")

    def __repr__(self) -> str:
        return (
            f"Booking(code={self.code}, user_id={self.user_id}, "
            f"hotel_id={self.hotel_id}, since={self.since}, "
            f"until={self.until}, status={self.status})"
        )
