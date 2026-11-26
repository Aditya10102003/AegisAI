import uuid

from sqlalchemy import (
    String,
    Integer,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from sqlalchemy.dialects.postgresql import UUID

from app.models.base import Base


class RiskProfile(Base):
    __tablename__ = "risk_profiles"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    employee_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("employees.id"),
        nullable=False,
        unique=True,
    )

    risk_score: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    risk_level: Mapped[str] = mapped_column(
        String(20),
        default="LOW",
    )

    incident_count: Mapped[int] = mapped_column(
        Integer,
        default=0,
    )

    employee = relationship("Employee")