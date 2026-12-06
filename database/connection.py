from sqlmodel import SQLModel, create_engine, Session
import os

database_file = "learning.db"
database_connection_string = os.getenv(
    "DATABASE_URL", f"sqlite:///{database_file}"
)
connect_args = {"check_same_thread": False}
engine = create_engine(
    database_connection_string,
    echo=True, 
    connect_args=connect_args,
)


def init_db() -> None:
    """Создаёт файл БД и все таблицы по моделям SQLModel."""
    SQLModel.metadata.create_all(engine)


def get_session():
    """Генератор сессии для Depends (внедрение зависимости FastAPI)."""
    with Session(engine) as session:
        yield session