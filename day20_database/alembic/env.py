import logging

from alembic import context

from models import Base, engine


logging.basicConfig(level=logging.INFO, format='%(message)s')

with engine.connect() as connection:
    context.configure(connection=connection, target_metadata=Base.metadata)

    with context.begin_transaction():
        context.run_migrations()
