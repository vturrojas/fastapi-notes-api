from pathlib import Path

import pytest
from alembic.config import Config
from sqlalchemy import create_engine, inspect

from alembic import command
from app.db.base import Base
from app.main import app


@pytest.mark.anyio
async def test_application_startup_does_not_create_unversioned_schema(monkeypatch) -> None:
    def fail_if_called(*args, **kwargs) -> None:
        raise AssertionError("application startup must not bypass Alembic migrations")

    monkeypatch.setattr(Base.metadata, "create_all", fail_if_called)

    async with app.router.lifespan_context(app):
        pass


def test_migrations_build_and_remove_modeled_schema_from_empty_database(tmp_path: Path) -> None:
    database_path = tmp_path / "migration-test.db"
    database_url = f"sqlite:///{database_path}"
    config = Config("alembic.ini")
    config.set_main_option("sqlalchemy.url", database_url)

    command.upgrade(config, "head")

    inspector = inspect(create_engine(database_url))
    assert set(inspector.get_table_names()) == {"alembic_version", "notes"}
    assert {column["name"] for column in inspector.get_columns("notes")} == {
        "id",
        "title",
        "body",
        "created_at",
        "updated_at",
        "deleted_at",
    }
    assert {index["name"] for index in inspector.get_indexes("notes")} == {
        "ix_notes_created_at",
        "ix_notes_deleted_at",
    }

    command.downgrade(config, "base")

    assert "notes" not in inspect(create_engine(database_url)).get_table_names()
