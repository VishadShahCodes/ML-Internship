"""add email column"""

from alembic import op
import sqlalchemy as sa


revision = '002'
down_revision = '001'


def upgrade() -> None:
    op.add_column('students', sa.Column('email', sa.String(), nullable=True))


def downgrade() -> None:
    op.drop_column('students', 'email')
