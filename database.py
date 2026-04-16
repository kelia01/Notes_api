from datetime import date
from typing import Dict, Optional

notes_db: Dict[int, dict] = {}

note_id_counter = 1

def get_next_id() -> int:
    """Generate the next available ID for a new note"""
    global note_id_counter
    current_id = note_id_counter
    note_id_counter += 1
    return current_id

def save_note(note_data: dict) -> dict:
    """Save a new note to the in-memory storage"""
    note_id = get_next_id()
    note_data["id"] = note_id
    notes_db[note_id] = note_data
    return note_data

def get_all_notes() -> list:
    """Retrieve all notes from the in-memory storage"""
    return list(notes_db.values())

def get_note_by_id(note_id: int) -> Optional[dict]:
    """Retrieve a single note by its ID"""
    return notes_db.get(note_id)

def update_note_by_id(note_id: int, updated_data: dict) -> Optional[dict]:
    """Update an existing note"""
    if note_id not in notes_db:
        return None

    original_note = notes_db[note_id]
    updated_note = {
        **original_note,
        **updated_data,
        "id": note_id,
        "created-at": original_note["created_at"]
    }

    notes_db[note_id] = updated_note
    return updated_note

def delete_note_by_id(note_id: int) -> bool:
    """Delete a note by its ID, returns true if deleted, false if not found"""
    if note_id in notes_db:
        del notes_db[note_id]
        return True
    return False
