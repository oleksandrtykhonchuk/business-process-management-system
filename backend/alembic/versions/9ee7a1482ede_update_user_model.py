"""update user model

Revision ID: 9ee7a1482ede
Revises: 8da160fb89cc
Create Date: 2026-07-16 12:01:31.131640

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9ee7a1482ede'
down_revision: Union[str, Sequence[str], None] = '8da160fb89cc'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
