from fastapi import APIRouter, HTTPException, Query, Request, status

from app.schemas.notes import NoteCreate, NoteOut, NoteUpdate

router = APIRouter(prefix="/notes", tags=["notes"])


def get_store(request: Request):
    return request.app.state.notes_store


@router.post("", response_model=NoteOut, status_code=status.HTTP_201_CREATED)
def create_note(payload: NoteCreate, request: Request) -> NoteOut:
    return get_store(request).create(payload)


@router.get("", response_model=list[NoteOut])
def list_notes(
    request: Request,
    offset: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
) -> list[NoteOut]:
    return get_store(request).list(offset=offset, limit=limit)


@router.get("/{note_id}", response_model=NoteOut)
def get_note(note_id: int, request: Request) -> NoteOut:
    note = get_store(request).get(note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.patch("/{note_id}", response_model=NoteOut)
def update_note(note_id: int, payload: NoteUpdate, request: Request) -> NoteOut:
    note = get_store(request).update(note_id, payload)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, request: Request) -> None:
    ok = get_store(request).delete(note_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Note not found")
    return None
