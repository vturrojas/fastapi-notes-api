import httpx
import pytest

from app.main import app


@pytest.mark.anyio
async def test_create_note_returns_201():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        resp = await ac.post("/notes", json={"title": "First", "body": "Hello"})
        assert resp.status_code == 201
        data = resp.json()
        assert data["id"] >= 1
        assert data["title"] == "First"
        assert "created_at" in data
        assert "updated_at" in data


@pytest.mark.anyio
async def test_get_missing_note_returns_404():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        resp = await ac.get("/notes/9999")
        assert resp.status_code == 404


@pytest.mark.anyio
async def test_patch_updates_only_one_field():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        create = await ac.post("/notes", json={"title": "T1", "body": "B1"})
        note_id = create.json()["id"]

        patch = await ac.patch(f"/notes/{note_id}", json={"body": "B2"})
        assert patch.status_code == 200
        patched = patch.json()
        assert patched["title"] == "T1"
        assert patched["body"] == "B2"


@pytest.mark.anyio
async def test_list_notes_paginates_with_limit_and_offset():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        # create 5 notes
        for i in range(1, 6):
            await ac.post("/notes", json={"title": f"T{i}", "body": ""})

        # get 2 notes starting at offset 1 => T2, T3
        resp = await ac.get("/notes", params={"offset": 1, "limit": 2})
        assert resp.status_code == 200
        payload = resp.json()
        titles = [n["title"] for n in payload["items"]]
        assert titles == ["T2", "T3"]
        assert payload["offset"] == 1
        assert payload["limit"] == 2
        assert payload["total"] == 5


@pytest.mark.anyio
async def test_list_notes_limit_is_capped_by_validation():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        resp = await ac.get("/notes", params={"limit": 1000})
        # FastAPI validation error
        assert resp.status_code == 422


@pytest.mark.anyio
async def test_soft_deleted_note_is_hidden_everywhere():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as ac:
        create = await ac.post("/notes", json={"title": "T1", "body": "B1"})
        note_id = create.json()["id"]

        # delete note
        resp = await ac.delete(f"/notes/{note_id}")
        assert resp.status_code == 204

        # get by id returns 404
        resp = await ac.get(f"/notes/{note_id}")
        assert resp.status_code == 404

        # list does not include it
        resp = await ac.get("/notes")
        payload = resp.json()
        assert payload["total"] == 0
        assert payload["items"] == []
