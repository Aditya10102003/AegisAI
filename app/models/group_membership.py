from sqlalchemy import ForeignKey
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.models.base import Base


class GroupMembership(Base):
    __tablename__ = "group_memberships"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    employee_id: Mapped[str] = mapped_column(
        ForeignKey("employees.id")
    )

    group_id: Mapped[int] = mapped_column(
        ForeignKey("access_groups.id")
    )

    employee = relationship(
        "Employee"
    )

    group = relationship(
        "AccessGroup",
        back_populates="memberships",
    )