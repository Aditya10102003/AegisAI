"""employee number required

Revision ID: a2a5935199ee
Revises: 591e6237a668
Create Date: 2026-11-12 18:35:41.928401

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a2a5935199ee'
down_revision: Union[str, Sequence[str], None] = '591e6237a668'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass