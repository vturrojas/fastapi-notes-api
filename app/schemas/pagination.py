from pydantic import BaseModel, Field

from app.schemas.notes import NoteOut


class NotesPage(BaseModel):
    items: list[NoteOut]
    offset: int = Field(ge=0)
    limit: int = Field(ge=1, le=100)
    total: int = Field(ge=0)
