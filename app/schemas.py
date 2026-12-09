from pydantic import BaseModel,ConfigDict,Field

class NoteCreate(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title:str = Field(
        min_length=1,
        max_length=100
    )

    content:str = Field(
        min_length=1,
        max_length=1000
    )

class NoteResponse(BaseModel):

    id:int
    title:str
    content:str
    owner:str

class NoteUpdate(BaseModel):
    model_config=ConfigDict(extra="forbid")

    title:str=Field(
        min_length=1,
        max_length=100
    )

    content:str=Field(
        min_length=1,
        max_length=1000
    )