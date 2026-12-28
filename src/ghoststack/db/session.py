from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from ghoststack.core.config import settings

engine = create_async_engine(settings.database_url, echo=False)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def check_db_connection() -> bool:
    """Rulează un simplu SELECT 1 ca să confirme că baza de date răspunde."""
    async with engine.connect() as conn:
        await conn.execute(text("SELECT 1"))
    return True