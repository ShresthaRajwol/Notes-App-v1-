from fastapi import FastAPI
from app.schemas import NoteCreate,NoteResponse
from app.routers import notes

app=FastAPI(
    title="Notes API",
    description="A secure Notes Management API",
    version="1.0.0"
)

app.include_router(notes.router)

@app.get("/")
def home():
    return{
        "message":"Welcome to Notes API"
    }

@app.get("/health")
def health_check():
    return{
        "status":"healthy"
    }

# @app.post("/notes",status_code=201)
# def create_note(note:NoteCreate):

#     return{
#         "message":"Note created successfully",
#         "note":note
#     } 

# @app.post("/notes", response_model=NoteResponse, status_code=201)
# def create_note(note: NoteCreate):

#     return {
#         "id": 1,
#         "title": note.title,
#         "content": note.content
#     }