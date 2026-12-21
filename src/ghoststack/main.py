from fastapi import FastAPI

app = FastAPI(
    title="GhostStack API",
    description="Multi-agent AI system that tracks architectural decisions and prevents tech debt.",
    version="0.1.0",
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Returnează starea serviciului (folosit de Docker, CI/CD și monitorizare)."""
    return {"status": "ok", "service": "ghoststack"}