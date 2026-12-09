import json
from pathlib import Path

DATA_FILE=Path(__file__).resolve().parents[2]/"data"/"notes.json"

def get_all_notes():

    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE,"r",encoding="utf-8") as file:
        notes = json.load(file)

    return notes

def save_all_notes(notes):

    DATA_FILE.parent.mkdir(parents=True,exist_ok=True)

    with open (DATA_FILE,"w",encoding="utf-8") as file:
        json.dump(notes,file,indent=4)

def get_note_by_id(note_id:int):
    notes=get_all_notes()

    for note in notes:
        if note["id"]==note_id:
            return note

    return None

def delete_note_by_id(note_id:int):
    notes=get_all_notes()

    updated_notes=[
        note for note in notes
        if note["id"]!=note_id
    ]

    if len(notes)==len(updated_notes):
        return False

    save_all_notes(updated_notes)

    return True



def update_note_by_id(note_id:int,update_data:dict):
    notes=get_all_notes()

    for note in notes:
        if(note["id"]==note_id):
           note.update(update_data)
           save_all_notes(notes)
           return note
    return None


    
