from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# ✅ Alembic Config object
config = context.config

# ✅ Setup logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ✅ IMPORTANT PART — IMPORT YOUR BASE AND MODELS
from database import Base, DATABASE_URL
import app.models.models as models  # <-- MUST IMPORT MODELS

# ✅ THIS IS WHAT AUTOGENERATE NEEDS
target_metadata = Base.metadata

# ✅ Override DB URL (recommended)
config.set_main_option("sqlalchemy.url", DATABASE_URL)


def run_migrations_offline():
    context.configure(
        url=DATABASE_URL,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()