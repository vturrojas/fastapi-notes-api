from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.notes import router as notes_router
from app.services.notes import NotesStore


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    app.state.notes_store = NotesStore.new()
    yield
    # Shutdown (nothing to clean up yet)


app = FastAPI(title="Notes API (Fast Track)", lifespan=lifespan)

app.include_router(notes_router)


@app.get("/health")
def health():
    return {"status": "ok"}
