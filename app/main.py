from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.database import init_db
from app.routers import clients, requests


STATIC_DIR = Path(__file__).resolve().parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    init_db()
    yield


app = FastAPI(
    title="Client Requests API",
    description="Система учета клиентов и заявок для логистичесских работ.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(clients.router)
app.include_router(requests.router)

# app.include_router(clients.router, prefix="/clients", tags=["Clients"])
# app.include_router(requests.router, prefix="/requests", tags=["Requests"])


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok"}
