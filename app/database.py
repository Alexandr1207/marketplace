import os
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import MetaData

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    # Если мы здесь, значит load_dotenv() не нашел файл или в файле нет этой переменной
    raise ValueError(
        "DATABASE_URL is None. Проверь: "
        "1. Файл .env лежит в корне проекта (рядом с папкой app). "
        "2. Внутри файла написано DATABASE_URL=sqlite+aiosqlite:///./marketplace.db. "
        f"Текущая рабочая директория: {os.getcwd()}"
    )

engine = create_async_engine(DATABASE_URL, connect_args={"check_same_thread": False})

async_session = async_sessionmaker(engine, expire_on_commit=False)


naming_convention = {
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s"
}


class Base(DeclarativeBase):
    metadata = MetaData(naming_convention=naming_convention)


async def get_db():
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()