from fastapi import FastAPI

app = FastAPI(
    title="AI Agent API",
    version="0.1.0",
)


@app.get("/")
async def root() -> dict[str, str]:
    """Return a basic health response."""
    return {"message": "AI Agent backend is running"}


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Return the application's health status."""
    return {"status": "healthy"}