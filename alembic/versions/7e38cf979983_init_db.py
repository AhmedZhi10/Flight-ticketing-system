"""init_db

Revision ID: 7e38cf979983
Revises:
Create Date: 2025-12-19 21:38:16.897610

"""

from collections.abc import Sequence

# revision identifiers, used by Alembic.
revision: str = "7e38cf979983"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
