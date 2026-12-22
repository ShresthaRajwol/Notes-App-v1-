import pytest
from app.services import notes_service


# ==========================================
# FIXTURE: Isolated in-memory test storage
# ==========================================

@pytest.fixture
def fake_notes(monkeypatch):
    test_notes = []

    # Replace get_all_notes()
    monkeypatch.setattr(
        notes_service,
        "get_all_notes",
        lambda: test_notes
    )

    # Replace save_all_notes()
    monkeypatch.setattr(
        notes_service,
        "save_all_notes",
        lambda notes: None
    )

    # Replace get_note_by_id()
    monkeypatch.setattr(
        notes_service,
        "get_note_by_id",
        lambda note_id: next(
            (note for note in test_notes if note["id"] == note_id),
            None
        )
    )

    # Replace delete_note_by_id()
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

    # Replace update_note_by_id()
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


# ==========================================
# CREATE TESTS
# ==========================================

def test_create_note(fake_notes):
    note_data = {
        "title": "Learning FastAPI",
        "content": "Testing with Pytest"
    }

    created_note = notes_service.create_note(note_data, "user_a")

    assert created_note["title"] == "Learning FastAPI"
    assert created_note["content"] == "Testing with Pytest"
    assert created_note["owner"] == "user_a"
    assert created_note["id"] == 1
    assert len(fake_notes) == 1


# ==========================================
# READ TESTS
# ==========================================

def test_get_notes_by_owner(fake_notes):
    fake_notes.extend([
        {"id": 1, "title": "Note A", "owner": "user_a"},
        {"id": 2, "title": "Note B", "owner": "user_b"},
        {"id": 3, "title": "Note C", "owner": "user_a"}
    ])

    result = notes_service.get_notes("user_a")

    assert len(result) == 2
    assert all(note["owner"] == "user_a" for note in result)


def test_get_note_by_owner(fake_notes):
    fake_notes.extend([
        {"id": 1, "title": "Note A", "owner": "user_a"},
        {"id": 2, "title": "Note B", "owner": "user_b"}
    ])

    result = notes_service.get_note(1, "user_a")

    assert result is not None
    assert result["owner"] == "user_a"


def test_prevent_cross_owner_note_retrieval(fake_notes):
    fake_notes.append(
        {"id": 1, "title": "Private Note", "owner": "user_a"}
    )

    result = notes_service.get_note(1, "user_b")

    assert result is None


def test_get_nonexistent_note(fake_notes):
    result = notes_service.get_note(99, "user_a")

    assert result is None


# ==========================================
# DELETE TESTS
# ==========================================

def test_delete_own_note(fake_notes):
    fake_notes.append(
        {"id": 1, "title": "Note A", "owner": "user_a"}
    )

    result = notes_service.delete_note(1, "user_a")

    assert result is True
    assert len(fake_notes) == 0


def test_prevent_cross_owner_note_deletion(fake_notes):
    fake_notes.append(
        {"id": 1, "title": "Note A", "owner": "user_a"}
    )

    result = notes_service.delete_note(1, "user_b")

    assert result is False
    assert len(fake_notes) == 1
    assert fake_notes[0]["owner"] == "user_a"


def test_delete_nonexistent_note(fake_notes):
    result = notes_service.delete_note(99, "user_a")

    assert result is False


# ==========================================
# UPDATE TESTS
# ==========================================

def test_update_own_note(fake_notes):
    fake_notes.append({
        "id": 1,
        "title": "Old Title",
        "content": "Old Content",
        "owner": "user_a"
    })

    update_data = {
        "title": "Updated Title",
        "content": "Updated Content"
    }

    result = notes_service.update_note(
        1,
        update_data,
        "user_a"
    )

    assert result is not None
    assert result["title"] == "Updated Title"
    assert result["content"] == "Updated Content"
    assert result["owner"] == "user_a"


def test_prevent_cross_owner_note_update(fake_notes):
    fake_notes.append({
        "id": 1,
        "title": "Original Title",
        "content": "Original Content",
        "owner": "user_a"
    })

    update_data = {
        "title": "Hacked Title",
        "content": "Unauthorized Change"
    }

    result = notes_service.update_note(
        1,
        update_data,
        "user_b"
    )

    assert result is None
    assert fake_notes[0]["title"] == "Original Title"
    assert fake_notes[0]["content"] == "Original Content"
    assert fake_notes[0]["owner"] == "user_a"


def test_update_nonexistent_note(fake_notes):
    update_data = {
        "title": "Updated Title"
    }

    result = notes_service.update_note(
        99,
        update_data,
        "user_a"
    )

    assert result is None