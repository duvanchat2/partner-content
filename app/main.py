import asyncio
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api import health, render, templates, transcribe
from app.cleanup import periodic_sweep
from app.config import get_settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(periodic_sweep(get_settings()))
    yield
    task.cancel()


app = FastAPI(title="Partner Content - taller de edicion", version="0.1.0", lifespan=lifespan)
app.include_router(health.router)
app.include_router(transcribe.router)
app.include_router(templates.router)
app.include_router(render.router)
