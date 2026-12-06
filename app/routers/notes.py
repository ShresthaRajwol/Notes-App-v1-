from fastapi import APIRouter
from app.schemas import NoteCreate, NoteResponse
from app.services.notes_service import create_note,get_notes

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

@router.post("/",response_model=NoteResponse,status_code=201)
def create_new_note(note:NoteCreate):
    created_note = create_note(note.model_dump())

    return created_note

@router.get("/",response_model=list[NoteResponse])
def read_notes():

    notes = get_notes()

    return notes