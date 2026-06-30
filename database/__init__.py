# database/__init__.py

from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from .models import Base # Импортируем описание наших таблиц (модели)
import config

# Создаем "движок" (engine) - основной объект для подключения к БД.
engine = create_async_engine(config.DATABASE_URL, echo=True) 
# echo=True будет выводить в консоль все SQL-запросы (полезно для отладки).

# Создаем "фабрику сессий". Сессия - это временное соединение с БД для выполнения операций.
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False # Объекты не будут "протухать" после коммита.
)

# Функция для инициализации БД: создает таблицы, если их нет.
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)