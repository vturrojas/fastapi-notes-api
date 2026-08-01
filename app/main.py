from fastapi import FastAPI

from app.api.notes import router as notes_router

app = FastAPI(title="Notes API (SQLite)")

app.include_router(notes_router)


@app.get("/health")
def health():
    return {"status": "ok"}
