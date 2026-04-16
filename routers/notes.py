from fastapi import APIRouter, HTTPException, status
from datetime import date
from typing import List

from models import NoteUpdate, NoteCreate, NoteResponse
from database import (
save_note, get_note_by_id, get_all_notes, get_next_id, delete_note_by_id, update_note_by_id
)


router = APIRouter(prefix="/notes", tags=["notes"])

@router.post("/", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
async def create_note(note: NoteCreate):
    note_data = {
        "title": note.title,
        "content": note.content,
        "created_at": date.today()
    }

    created_note = save_note(note_data)

    return created_note

@router.get("/", response_model=List[NoteResponse])
async def get_notes():
    return get_all_notes()

@router.get("/{note_id}", response_model=NoteResponse)
async def get_note(note_id: int):

    note = get_note_by_id(note_id)

    if note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note with id {note_id} not found"
        )

    return note

@router.put("/{note_id}", response_model=NoteResponse)
async def update_note(note_id: int, note_update: NoteUpdate):
    updated_data = note_update.dict(exclude_unset=True)

    if not updated_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No fields to update"
        )

    updated_note = update_note_by_id(note_id, updated_data)

    if updated_note is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note with id {note_id} not found"
        )

    return updated_note

@router.delete("/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note(note_id: int):
    deleted = delete_note_by_id(note_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Note with id {note_id} not found"
        )

    return None