from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

class NoteCreate(BaseModel):
    """Used creating a new note."""
    title: str = Field(..., min_length=1, max_length=100, description="Note title")
    content: str = Field(..., min_length=1, description="Note content")


class NoteUpdate(BaseModel):
    """Used updating a note."""
    title: Optional[str] = Field(None, min_length=1, max_length=100)
    content: Optional[str] = Field(None, min_length=1)


class NoteResponse(BaseModel):
    """Used sending the note back to the user"""
    id: int
    title: str
    content: str
    created_at: date


    class Config:
        from_attributes = True