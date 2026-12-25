
import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.auth import create_access_token
from app.services import notes_service


# =====================================
# TEST CLIENT
# =====================================

client = TestClient(app)


# =====================================
# JWT HELPER FUNCTIONS
# =====================================

def get_token(username: str):
    return create_access_token({"sub": username})


def get_headers(username: str):
    token = get_token(username)

    return {
        "Authorization": f"Bearer {token}"
    }


# =====================================
# TEST DATABASE FIXTURE
# =====================================

@pytest.fixture
def fake_notes(monkeypatch):
    test_notes = []

    # Mock reading all notes
    monkeypatch.setattr(
        notes_service,
        "get_all_notes",
        lambda: test_notes
    )

    # Prevent writing to real JSON storage
    monkeypatch.setattr(
        notes_service,
        "save_all_notes",
        lambda notes: None
    )

    # Mock retrieving a note by ID
    monkeypatch.setattr(
        notes_service,
        "get_note_by_id",
        lambda note_id: next(
            (note for note in test_notes if note["id"] == note_id),
            None
        )
    )

    # Mock deleting a note
    def fake_delete_note_by_id(note_id):
        for note in test_notes:
            if note["id"] == note_id:
                test_notes.remove(note)
                return True

        return False

    monkeypatch.setattr(
        notes_service,
        "delete_note_by_id",
        fake_delete_note_by_id
    )

    # Mock updating a note
    def fake_update_note_by_id(note_id, update_data):
        for note in test_notes:
            if note["id"] == note_id:
                note.update(update_data)
                return note

        return None

    monkeypatch.setattr(
        notes_service,
        "update_note_by_id",
        fake_update_note_by_id
    )

    return test_notes


# =====================================
# JWT AUTHENTICATION TESTS
# =====================================

def test_missing_token():
    response = client.get("/notes/")

    assert response.status_code == 401


def test_invalid_token():
    headers = {
        "Authorization": "Bearer invalid_token"
    }

    response = client.get("/notes/", headers=headers)

    assert response.status_code == 401


def test_valid_token():
    headers = get_headers("user_a")

    response = client.get("/notes/", headers=headers)

    assert response.status_code == 200


def test_different_users_can_authenticate():
    headers_a = get_headers("user_a")
    headers_b = get_headers("user_b")

    response_a = client.get("/notes/", headers=headers_a)
    response_b = client.get("/notes/", headers=headers_b)

    assert response_a.status_code == 200
    assert response_b.status_code == 200


# =====================================
# BOLA / IDOR TESTS
# =====================================

def test_user_can_create_own_note(fake_notes):
    headers = get_headers("user_a")

    response = client.post(
        "/notes/",
        headers=headers,
        json={
            "title": "Private Note",
            "content": "This belongs to user A"
        }
    )

    assert response.status_code == 201
    assert response.json()["owner"] == "user_a"


def test_user_can_retrieve_own_note(fake_notes):
    headers = get_headers("user_a")

    create_response = client.post(
        "/notes/",
        headers=headers,
        json={
            "title": "My Note",
            "content": "My private content"
        }
    )

    note_id = create_response.json()["id"]

    response = client.get(
        f"/notes/{note_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["owner"] == "user_a"


def test_prevent_cross_owner_retrieval(fake_notes):
    headers_a = get_headers("user_a")
    headers_b = get_headers("user_b")

    create_response = client.post(
        "/notes/",
        headers=headers_a,
        json={
            "title": "Private Note",
            "content": "Owned by user A"
        }
    )

    note_id = create_response.json()["id"]

    response = client.get(
        f"/notes/{note_id}",
        headers=headers_b
    )

    assert response.status_code == 404


def test_prevent_cross_owner_update(fake_notes):
    headers_a = get_headers("user_a")
    headers_b = get_headers("user_b")

    create_response = client.post(
        "/notes/",
        headers=headers_a,
        json={
            "title": "Original Title",
            "content": "Original Content"
        }
    )

    note_id = create_response.json()["id"]

    response = client.put(
        f"/notes/{note_id}",
        headers=headers_b,
        json={
            "title": "Hacked Title",
            "content": "Unauthorized Modification"
        }
    )

    assert response.status_code == 404

    assert fake_notes[0]["title"] == "Original Title"
    assert fake_notes[0]["content"] == "Original Content"


def test_prevent_cross_owner_deletion(fake_notes):
    headers_a = get_headers("user_a")
    headers_b = get_headers("user_b")

    create_response = client.post(
        "/notes/",
        headers=headers_a,
        json={
            "title": "Protected Note",
            "content": "This must not be deleted"
        }
    )

    note_id = create_response.json()["id"]

    response = client.delete(
        f"/notes/{note_id}",
        headers=headers_b
    )

    assert response.status_code == 404

    assert len(fake_notes) == 1
    assert fake_notes[0]["owner"] == "user_a"


# =====================================
# PUT TESTS
# =====================================

def test_user_can_update_own_note(fake_notes):
    headers = get_headers("user_a")

    create_response = client.post(
        "/notes/",
        headers=headers,
        json={
            "title": "Original Title",
            "content": "Original Content"
        }
    )

    note_id = create_response.json()["id"]

    response = client.put(
        f"/notes/{note_id}",
        headers=headers,
        json={
            "title": "Updated Title",
            "content": "Updated Content"
        }
    )

    assert response.status_code == 200
    assert response.json()["id"] == note_id
    assert response.json()["title"] == "Updated Title"
    assert response.json()["content"] == "Updated Content"


def test_put_is_idempotent(fake_notes):
    headers = get_headers("user_a")

    # Create a note
    create_response = client.post(
        "/notes/",
        headers=headers,
        json={
            "title": "Original Title",
            "content": "Original Content"
        }
    )

    assert create_response.status_code == 201

    note_id = create_response.json()["id"]

    update_data = {
        "title": "Updated Title",
        "content": "Updated Content"
    }

    # First PUT request
    first_response = client.put(
        f"/notes/{note_id}",
        headers=headers,
        json=update_data
    )

    # Second identical PUT request
    second_response = client.put(
        f"/notes/{note_id}",
        headers=headers,
        json=update_data
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 200

    # Both responses should represent the same resource state
    assert first_response.json() == second_response.json()

    # Note ID should remain unchanged
    assert second_response.json()["id"] == note_id

    # No duplicate notes should be created
    assert len(fake_notes) == 1

    # Verify final stored state
    assert fake_notes[0]["title"] == "Updated Title"
    assert fake_notes[0]["content"] == "Updated Content"


# =====================================
# DELETE TESTS
# =====================================

def test_user_can_delete_own_note(fake_notes):
    headers = get_headers("user_a")

    create_response = client.post(
        "/notes/",
        headers=headers,
        json={
            "title": "Delete Me",
            "content": "Testing DELETE"
        }
    )

    note_id = create_response.json()["id"]

    response = client.delete(
        f"/notes/{note_id}",
        headers=headers
    )

    assert response.status_code == 204
    assert response.content == b""
    assert len(fake_notes) == 0


def test_delete_is_idempotent(fake_notes):
    headers = get_headers("user_a")

    create_response = client.post(
        "/notes/",
        headers=headers,
        json={
            "title": "Delete Test",
            "content": "Testing repeated deletion"
        }
    )

    note_id = create_response.json()["id"]

    # First DELETE
    first_response = client.delete(
        f"/notes/{note_id}",
        headers=headers
    )

    # Second DELETE
    second_response = client.delete(
        f"/notes/{note_id}",
        headers=headers
    )

    assert first_response.status_code == 204
    assert second_response.status_code == 404

    # Resource must remain deleted
    assert len(fake_notes) == 0

def test_user_can_patch_own_note(fake_notes):
    headers = get_headers("user_a")

    # Create a note
    response = client.post(
        "/notes/",
        json={
            "title": "Python",
            "content": "Learning FastAPI"
        },
        headers=headers
    )

    note_id = response.json()["id"]

    # Update only the title
    response = client.patch(
        f"/notes/{note_id}",
        json={
            "title": "Application Security"
        },
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Application Security"
    assert response.json()["content"] == "Learning FastAPI"


def test_patch_does_not_modify_other_users_note(fake_notes):
    user_a_headers = get_headers("user_a")
    user_b_headers = get_headers("user_b")

    # User A creates a note
    response = client.post(
        "/notes/",
        json={
            "title": "Private Note",
            "content": "User A content"
        },
        headers=user_a_headers
    )

    note_id = response.json()["id"]

    # User B attempts to modify it
    response = client.patch(
        f"/notes/{note_id}",
        json={
            "title": "Modified by User B"
        },
        headers=user_b_headers
    )

    assert response.status_code == 404

    # Verify original data remains unchanged
    assert fake_notes[0]["title"] == "Private Note"
    assert fake_notes[0]["content"] == "User A content"


def test_patch_requires_at_least_one_field(fake_notes):
    headers = get_headers("user_a")

    response = client.post(
        "/notes/",
        json={
            "title": "Python",
            "content": "Learning FastAPI"
        },
        headers=headers
    )

    note_id = response.json()["id"]

    response = client.patch(
        f"/notes/{note_id}",
        json={},
        headers=headers
    )

    assert response.status_code == 422


def test_patch_rejects_null_values(fake_notes):
    headers = get_headers("user_a")

    response = client.post(
        "/notes/",
        json={
            "title": "Python",
            "content": "Learning FastAPI"
        },
        headers=headers
    )

    note_id = response.json()["id"]

    response = client.patch(
        f"/notes/{note_id}",
        json={
            "title": None
        },
        headers=headers
    )

    assert response.status_code == 422


def test_patch_is_idempotent(fake_notes):
    headers = get_headers("user_a")

    response = client.post(
        "/notes/",
        json={
            "title": "Python",
            "content": "Learning FastAPI"
        },
        headers=headers
    )

    note_id = response.json()["id"]

    patch_data = {
        "title": "Application Security"
    }

    first_response = client.patch(
        f"/notes/{note_id}",
        json=patch_data,
        headers=headers
    )

    second_response = client.patch(
        f"/notes/{note_id}",
        json=patch_data,
        headers=headers
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 200

    assert first_response.json() == second_response.json()
    assert len(fake_notes) == 1

    assert fake_notes[0]["title"] == "Application Security"
    assert fake_notes[0]["content"] == "Learning FastAPI"
    