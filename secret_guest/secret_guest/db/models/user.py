from datetime import date

from sqlalchemy import Date, ForeignKey, Integer, String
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
    # status: Mapped[str] = mapped_column(String(128), nullable=False)  # TODO: is needed?

    def __repr__(self) -> str:
        return f"User(email={self.email}, password_hash={self.password_hash}, first_name={self.first_name}, last_name={self.last_name}, phone={self.phone}, dob={self.dob})"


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
