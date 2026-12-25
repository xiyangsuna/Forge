"""FastAPI application entry point for Forge."""

from fastapi import FastAPI

from app.metadata import APP_DESCRIPTION, APP_NAME, APP_VERSION

app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description=APP_DESCRIPTION,
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "name": APP_NAME,
        "version": APP_VERSION,
        "status": "ok",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
