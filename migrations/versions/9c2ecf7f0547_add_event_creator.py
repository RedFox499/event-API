"""Add event creator

Revision ID: 9c2ecf7f0547
Revises: cf9c2f09ef3f
Create Date: 2026-12-02 17:06:01.040373

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9c2ecf7f0547'
down_revision: Union[str, Sequence[str], None] = 'cf9c2f09ef3f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'event',
        sa.Column('creator_id', sa.Integer(), nullable=False)
    )
    op.create_foreign_key(
        'fk_event_creator_id_users',
        'event',
        'users',
        ['creator_id'],
        ['id']
    )


def downgrade() -> None:
    op.drop_constraint(
        'fk_event_creator_id_users',
        'event',
        type_='foreignkey'
    )
    op.drop_column('event', 'creator_id')