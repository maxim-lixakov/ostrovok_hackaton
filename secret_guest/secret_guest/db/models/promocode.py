from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class Promocode(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(128), nullable=False, unique=True)
    description: Mapped[str] = mapped_column(Text)
    expiration_date: Mapped[date] = mapped_column(Date, nullable=False)
    discount_rate: Mapped[int] = mapped_column(Integer)

    def __repr__(self) -> str:
        return (
            f"Promocode(code={self.code}, description={self.description}, "
            f"expiration_date={self.expiration_date}, "
            f"discount_rate={self.discount_rate})"
        )


class PromocodeActivation(Base, TimestampMixin):
    promocode_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("promocode.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    )
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("role.id", ondelete="CASCADE"),
        primary_key=True,
    )
    activated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    def __repr__(self) -> str:
        return (
            f"PromocodeActivation(promocode_id={self.promocode_id}, "
            f"user_id={self.user_id}, activated_at={self.activated_at})"
        )
