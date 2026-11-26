from datetime import datetime

from sqlalchemy import (
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.models.base import Base


class AccessUsage(Base):
    __tablename__ = "access_usage"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    employee_id: Mapped[str] = mapped_column(
        ForeignKey("employees.id")
    )

    group_id: Mapped[int] = mapped_column(
        ForeignKey("access_groups.id")
    )

    last_used: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
    )

    access_count: Mapped[int] = mapped_column(
        default=0
    )

    employee = relationship(
        "Employee"
    )

    group = relationship(
        "AccessGroup"
    )
