from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class User(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(256), nullable=False, unique=True)
    password_hash: Mapped[str] = mapped_column(String(256), nullable=False)
    first_name: Mapped[str] = mapped_column(String(256), nullable=False)
    last_name: Mapped[str] = mapped_column(
        String(256),
        nullable=False,
        server_default="",
    )
    phone: Mapped[str] = mapped_column(String(256), nullable=False)
    dob: Mapped[date] = mapped_column(Date)

    # Django-compatible fields
    username: Mapped[str] = mapped_column(String(150), nullable=False, unique=True)
    last_login: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    is_superuser: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_staff: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)
    date_joined: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow
    )

    def __repr__(self) -> str:
        return (
            f"User(email={self.email}, password_hash={self.password_hash}, "
            f"first_name={self.first_name}, last_name={self.last_name}, "
            f"phone={self.phone}, dob={self.dob})"
        )


class UserRole(Base, TimestampMixin):
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("user.id", ondelete="CASCADE"),
        primary_key=True,
        index=True,
    )
    role_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("role.id", ondelete="CASCADE"),
        primary_key=True,
    )

    def __repr__(self) -> str:
        return f"UserRole(user_id={self.user_id}, role_id={self.role_id})"
