from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.notes import router as notes_router
from app.db.base import Base
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    Base.metadata.create_all(bind=engine)
    yield
    # shutdown (nothing needed yet)


app = FastAPI(title="Notes API (SQLite)", lifespan=lifespan)

app.include_router(notes_router)


@app.get("/health")
def health():
    return {"status": "ok"}
