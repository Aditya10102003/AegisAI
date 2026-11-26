from sqlalchemy import ForeignKey
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.models.base import Base


class GroupResource(Base):
    __tablename__ = "group_resources"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    group_id: Mapped[int] = mapped_column(
        ForeignKey("access_groups.id")
    )

    resource_id: Mapped[str] = mapped_column(
        ForeignKey("resources.id")
    )

    group = relationship(
        "AccessGroup",
        back_populates="resources",
    )

    resource = relationship(
        "Resource"
    )