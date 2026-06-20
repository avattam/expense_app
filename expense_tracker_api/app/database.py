from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase
from app.config import settings

# Create database engine
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,  # Set to True to log SQL statements in development
)

# Create session maker
async_session = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)

# Declarative base class
class Base(DeclarativeBase):
    pass

# DB session dependency
async def get_db():
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()
