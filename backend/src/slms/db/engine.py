
from datetime import UTC, datetime
from pathlib import Path

from sqlalchemy import create_engine, make_url
from sqlalchemy.orm import sessionmaker

from slms.db.base import Base


def build_engine(database_url):
    url = make_url(database_url)

    # Ensure the parent directory exists for file-backed SQLite databases.
    if url.get_backend_name() == "sqlite" and url.database not in (None, "", ":memory:"):
        db_path = Path(url.database).expanduser()
        if not db_path.is_absolute():
            db_path = Path.cwd() / db_path
        db_path.parent.mkdir(parents=True, exist_ok=True)

    connect_args = {"check_same_thread": False} if url.get_backend_name() == "sqlite" else {}
    return create_engine(
        database_url,
        connect_args=connect_args,
        pool_pre_ping=True,
    )


def initialize_database(engine) -> None:
    Base.metadata.create_all(bind=engine)


def build_session_factory(engine):
    return sessionmaker(bind=engine, autoflush=False, autocommit=False)

def utc_now() -> datetime:
    """Return current UTC time as a naive datetime."""
    return datetime.now(UTC).replace(tzinfo=None)