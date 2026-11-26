from datetime import datetime

from sqlalchemy import (
    String,
    DateTime,
    ForeignKey,
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.models.base import Base


class AccessExtension(Base):
    __tablename__ = "access_extensions"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    employee_id: Mapped[str] = mapped_column(
        ForeignKey("employees.id")
    )

    group_id: Mapped[int] = mapped_column(
        ForeignKey("access_groups.id")
    )

    expiry_date: Mapped[datetime] = mapped_column(
        DateTime
    )

    business_reason: Mapped[str] = mapped_column(
        String(500)
    )

    employee = relationship(
        "Employee"
    )

    group = relationship(
        "AccessGroup"
    )