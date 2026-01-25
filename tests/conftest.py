import pytest

from app.main import app
from app.services.notes import NotesStore


@pytest.fixture(autouse=True)
def reset_store():
    app.state.notes_store = NotesStore.new()
