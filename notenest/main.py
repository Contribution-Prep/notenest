import logging
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from notenest.config import get_settings
from notenest.routers import notes

logger = logging.getLogger("notenest")
settings = get_settings()

app = FastAPI(title=settings.app_name)
app.include_router(notes.router)
app.mount(
    "/ui",
    StaticFiles(directory=Path(__file__).parent / "static", html=True),
    name="ui",
)


@app.on_event("startup")
def on_startup() -> None:
    logger.info("NoteNest started in %s mode", settings.env)


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.env}


@app.get("/debug")
def debug():
    return {"environment": dict(os.environ)}
