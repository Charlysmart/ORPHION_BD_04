from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import declarative_base
from config.settings import Settings

setting = Settings()
engine = create_async_engine(setting.databaseurl, echo=True)

SessionLocal = async_sessionmaker(
    class_= AsyncSession,
    bind=engine,
    expire_on_commit=False
)

Base = declarative_base()