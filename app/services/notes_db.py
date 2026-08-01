from __future__ import annotations

from datetime import UTC, datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.models import Note
from app.schemas.notes import NoteCreate, NoteOut, NoteUpdate


def to_schema(n: Note) -> NoteOut:
    return NoteOut(
        id=n.id,
        title=n.title,
        body=n.body,
        created_at=n.created_at,
        updated_at=n.updated_at,
    )


def create(db: Session, payload: NoteCreate) -> NoteOut:
    n = Note(title=payload.title, body=payload.body)
    db.add(n)
    db.commit()
    db.refresh(n)
    return to_schema(n)


def list_notes(db: Session, offset: int = 0, limit: int = 20) -> list[NoteOut]:
    stmt = (
        select(Note).where(Note.deleted_at.is_(None)).order_by(Note.id).offset(offset).limit(limit)
    )
    notes = db.execute(stmt).scalars().all()
    return [to_schema(n) for n in notes]


def count_notes(db: Session) -> int:
    stmt = select(func.count()).select_from(Note).where(Note.deleted_at.is_(None))
    return int(db.execute(stmt).scalar_one())


def get(db: Session, note_id: int) -> NoteOut | None:
    n = db.get(Note, note_id)
    if not n or n.deleted_at is not None:
        return None
    return to_schema(n)


def update(db: Session, note_id: int, payload: NoteUpdate) -> NoteOut | None:
    n = db.get(Note, note_id)
    if not n or n.deleted_at is not None:
        return None

    if payload.title is not None:
        n.title = payload.title
    if payload.body is not None:
        n.body = payload.body

    db.commit()
    db.refresh(n)
    return to_schema(n)


def delete(db: Session, note_id: int) -> bool:
    n = db.get(Note, note_id)
    if not n or n.deleted_at is not None:
        return False

    n.deleted_at = datetime.now(UTC)
    db.commit()
    return True
