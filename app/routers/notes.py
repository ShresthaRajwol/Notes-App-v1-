from fastapi import APIRouter, HTTPException, Depends,Query
from app.schemas import NoteCreate, NoteResponse, NoteUpdate, NotePatch

from app.services.notes_service import (
    create_note,
    get_notes,
    get_note,
    delete_note as delete_note_service,
    update_note as update_note_service,
    patch_note as patch_note_service
)

from app.auth import get_current_user

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

@router.post("/",response_model=NoteResponse,status_code=201)
def create_new_note(note:NoteCreate,
                    current_user: dict = Depends(get_current_user)
                    ):
    # created_note = create_note(note.model_dump())
      owner=current_user["username"]
      created_note= create_note(note.model_dump(), owner)

      return created_note

@router.get("/",response_model=list[NoteResponse])
def read_notes(limit: int = Query(default=10, ge=1, le=100),
               skip: int = Query(default=0, ge=0),
     current_user: dict = Depends(get_current_user)
     ):

    notes = get_notes(current_user["username"],limit,skip)
    

    return notes

@router.get("/{note_id}",response_model=NoteResponse)
def read_note(note_id:int,
              current_user: dict = Depends(get_current_user)
              ):
    owner=current_user["username"]
    note=get_note(note_id,owner)

    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )
    return note

@router.delete("/{note_id}",status_code=204)
def delete_note(note_id:int,
                current_user:dict=Depends(get_current_user)
                ):
     owner=current_user["username"]
     deleted=delete_note_service(note_id,owner)

     if not deleted:
          raise HTTPException(
               status_code=404,
               detail="Note not found"
          )
     return None 

@router.put("/{note_id}", response_model=NoteResponse)
def update_note(note_id:int,
                note:NoteUpdate,
                current_user:dict=Depends(get_current_user)):
     owner = current_user["username"]
     updated_note=update_note_service(note_id,note.model_dump(),owner)

     if updated_note is None:
          raise HTTPException(
               status_code=404,
               detail="Note not found"
          )
     return updated_note

@router.patch("/{note_id}", response_model=NoteResponse)
def patch_existing_note(
    note_id: int,
    note: NotePatch,
    current_user: dict = Depends(get_current_user)
):
    owner = current_user["username"]

    update_data = note.model_dump(exclude_unset=True)

    updated_note = patch_note_service(
        note_id,
        update_data,
        owner
    )

    if updated_note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return updated_note
     
    



