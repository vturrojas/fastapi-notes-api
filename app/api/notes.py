from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.notes import NoteCreate, NoteOut, NoteUpdate
from app.schemas.pagination import NotesPage
from app.services import notes_db

router = APIRouter(prefix="/notes", tags=["notes"])


@router.post("", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
def create_note(payload: NoteCreate, db: Session = Depends(get_db)) -> NoteOut:
    return notes_db.create(db, payload)


@router.get("", response_model=NotesPage)
def list_notes(
    db: Session = Depends(get_db),
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
) -> NotesPage:
    items = notes_db.list_notes(db, offset=offset, limit=limit)
    total = notes_db.count_notes(db)
    return NotesPage(items=items, offset=offset, limit=limit, total=total)


@router.get("/{note_id}", response_model=NoteOut)
def get_note(note_id: int, db: Session = Depends(get_db)) -> NoteOut:
    note = notes_db.get(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.patch("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, payload: NoteUpdate, db: Session = Depends(get_db)) -> NoteOut:
    note = notes_db.update(db, note_id, payload)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: Session = Depends(get_db)) -> None:
    ok = notes_db.delete(db, note_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Note not found")
    return None
