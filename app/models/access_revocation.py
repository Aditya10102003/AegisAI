from sqlalchemy import (
    String,
    ForeignKey,
)
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.models.base import Base


class AccessRevocation(Base):
    __tablename__ = "access_revocations"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    employee_id: Mapped[str] = mapped_column(
        ForeignKey("employees.id")
    )

    group_id: Mapped[int] = mapped_column(
        ForeignKey("access_groups.id")
    )

    reason: Mapped[str] = mapped_column(
        String(500)
    )

    employee = relationship(
        "Employee"
    )

    group = relationship(
        "AccessGroup"
    )