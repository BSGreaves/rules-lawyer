from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routes import health, query, upload


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup: initialise stores, warm caches, etc.
    yield
    # shutdown: flush buffers, close connections


app = FastAPI(title="rules-lawyer", version="0.1.0", lifespan=lifespan)

app.include_router(health.router)
app.include_router(upload.router)
app.include_router(query.router)
