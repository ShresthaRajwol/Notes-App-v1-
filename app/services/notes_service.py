from app.repositories.notes_repository import(
    get_all_notes,
    save_all_notes,
    get_note_by_id,
    delete_note_by_id,
    update_note_by_id
)

def create_note(note_data:dict,owner:str)->dict:

    notes = get_all_notes()

    next_id= max(
        (note["id"] for note in notes),
        default=0
    )+1

    new_note={
        "id":next_id,
        **note_data,
        "owner":owner
    }

    notes.append(new_note)

    save_all_notes(notes)

    return new_note

def get_notes(owner:str,
              limit: int = 10,
              skip: int = 0,)->list[dict]:
    notes=get_all_notes()

    user_notes=[
        note for note in notes
        if note.get("owner")==owner
    ]
    return user_notes[skip:skip+limit]

def get_note(note_id: int,owner:str):
    note=get_note_by_id(note_id)

    if note is None:
        return None

    if note.get("owner")!=owner:
        return None
    
    return note

def delete_note(note_id:int,owner:str)->bool:
    note=get_note_by_id(note_id)

    if note is None:
        return False

    if note.get("owner")!=owner:
        return False

    return delete_note_by_id(note_id)


def update_note(note_id: int, update_data: dict, owner: str):
    note=get_note_by_id(note_id)

    if note is None:
        return None

    if note.get("owner")!=owner:
        return None

    updated_note= update_note_by_id(note_id,update_data)

    return updated_note


def patch_note(note_id: int, update_data: dict, owner: str):
    note = get_note_by_id(note_id)

    if note is None:
        return None

    if note.get("owner") != owner:
        return None

    updated_note = update_note_by_id(note_id, update_data)

    return updated_note