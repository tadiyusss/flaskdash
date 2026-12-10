"""setting value nullable

Revision ID: e43d481c6c8e
Revises: 026b9e12e2c2
Create Date: 2026-07-20 17:23:55.491476

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision = 'e43d481c6c8e'
down_revision = '026b9e12e2c2'
branch_labels = None
depends_on = None


def upgrade():
    op.alter_column(
        'setting',
        'value',
        existing_type=sa.Text(),
        type_=sa.Text(),
        existing_nullable=False,
        nullable=True
    )


def downgrade():
    op.alter_column(
        'setting',
        'value',
        existing_type=sa.Text(),
        type_=sa.Text(),
        existing_nullable=True,
        nullable=False
    )
