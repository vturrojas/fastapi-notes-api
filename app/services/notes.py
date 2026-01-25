from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List

from app.schemas.notes import NoteCreate, NoteUpdate, NoteOut


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class NotesStore:
    _notes: Dict[int, NoteOut]
    _next_id: int

    @classmethod
    def new(cls) -> "NotesStore":
        return cls(_notes={}, _next_id=1)

    def create(self, payload: NoteCreate) -> NoteOut:
        now = utcnow()
        note = NoteOut(
            id=self._next_id,
            title=payload.title,
            body=payload.body,
            created_at=now,
            updated_at=now,
        )
        self._notes[note.id] = note
        self._next_id += 1
        return note

    def list(self, offset: int = 0, limit: int = 20) -> List[NoteOut]:
        keys = sorted(self._notes.keys())
        sliced = keys[offset : offset + limit]
        return [self._notes[k] for k in sliced]

    def get(self, note_id: int) -> NoteOut | None:
        return self._notes.get(note_id)

    def update(self, note_id: int, payload: NoteUpdate) -> NoteOut | None:
        existing = self._notes.get(note_id)
        if not existing:
            return None

        data = existing.model_dump()
        if payload.title is not None:
            data["title"] = payload.title
        if payload.body is not None:
            data["body"] = payload.body

        data["updated_at"] = utcnow()
        updated = NoteOut(**data)
        self._notes[note_id] = updated
        return updated

    def delete(self, note_id: int) -> bool:
        return self._notes.pop(note_id, None) is not None
