from sqlalchemy import Boolean, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from secret_guest.db.mixins import TimestampMixin
from secret_guest.db.models.base import Base


class CriterionAnswer(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    criterion_id: Mapped[int] = mapped_column(
        ForeignKey("criterion.id"),
        nullable=False,
    )
    visit_id: Mapped[int] = mapped_column(ForeignKey("visit.id"), nullable=False)
    rate: Mapped[int] = mapped_column(Integer, nullable=True)
    comment: Mapped[str] = mapped_column(Text, nullable=True)
    measurement_value: Mapped[float] = mapped_column(Float, nullable=True)
    measurement_unit: Mapped[str] = mapped_column(String(50), nullable=True)
    time_value: Mapped[int] = mapped_column(Integer, nullable=True)  # Time in minutes
    checklist_items: Mapped[str] = mapped_column(
        Text, nullable=True
    )  # JSON string for checklist
    is_positive: Mapped[bool] = mapped_column(
        Boolean, nullable=True
    )  # For yes/no questions
    evidence_photos: Mapped[str] = mapped_column(
        Text, nullable=True
    )  # JSON string of photo URLs

    visit = relationship("Visit", back_populates="criteria_answers", uselist=False)
    photos = relationship(
        "CriterionAnswerPhoto",
        back_populates="criterion_answer",
        cascade="all, delete-orphan",
    )

    def __repr__(self) -> str:
        return (
            f"CriterionAnswer(id={self.id}, criterion_id={self.criterion_id}, "
            f"visit_id={self.visit_id}, rate={self.rate})"
        )


class CriterionAnswerPhoto(Base, TimestampMixin):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    criterion_answer_id: Mapped[int] = mapped_column(
        ForeignKey("criterion_answer.id"),
        nullable=False,
    )
    s3_url: Mapped[str] = mapped_column(String(255), nullable=False)

    criterion_answer = relationship("CriterionAnswer", back_populates="photos")

    def __repr__(self) -> str:
        return (
            f"CriterionAnswerPhoto(id={self.id}, "
            f"criterion_answer_id={self.criterion_answer_id}, "
            f"s3_url={self.s3_url})"
        )
