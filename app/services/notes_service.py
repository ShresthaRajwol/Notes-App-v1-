from app.repositories.notes_repository import(
    get_all_notes,
    save_all_notes,
    get_note_by_id
)

def create_note(note_data:dict)->dict:

    notes = get_all_notes()

    next_id= max(
        (note["id"] for note in notes),
        default=0
    )+1

    new_note={
        "id":next_id,
        **note_data
    }

    notes.append(new_note)

    save_all_notes(notes)

    return new_note

def get_notes() -> list[dict]:
    return get_all_notes()

def get_note(note_id: int):
    return get_note_by_id(note_id)