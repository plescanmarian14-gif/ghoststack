from contextlib import asynccontextmanager

from fastapi import FastAPI
from ghoststack.api.decisions import router as decisions_router
from ghoststack.db.session import check_db_connection, init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(
    title="GhostStack API",
    description="Multi-agent AI system that tracks architectural decisions and prevents tech debt.",
    version="0.1.0",
    lifespan=lifespan,
)
app.include_router(decisions_router)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Returnează starea serviciului și a bazei de date."""
    db_status = "ok"
    try:
        await check_db_connection()
    except Exception:
        db_status = "error"

    return {"status": "ok", "service": "ghoststack", "database": db_status}