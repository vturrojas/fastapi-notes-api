from fastapi import FastAPI
from app.api.notes import router as notes_router
from app.services.notes import NotesStore

app = FastAPI(title="Notes API (Fast Track)")

@app.on_event("startup")
def startup():
    app.state.notes_store = NotesStore.new()

app.include_router(notes_router)

@app.get("/health")
def health():
    return {"status": "ok"}
