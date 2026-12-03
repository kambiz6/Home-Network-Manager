from fastapi import FastAPI

app = FastAPI(
    title="Home Network Manager",
    version="0.1.0",
    description="Local Windows host service for Home Network Manager.",
)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Return service status. This endpoint does not expose private data."""
    return {
        "status": "ok",
        "service": "home-network-manager",
        "version": "0.1.0",
    }
