from fastapi import APIRouter, Depends, HTTPException, Query

from notenest.deps import get_store
from notenest.models import Note, NoteCreate, NoteUpdate
from notenest.storage import NoteStore

router = APIRouter(prefix="/notes", tags=["notes"])


@router.post("", response_model=Note, status_code=201)
def create_note(data: NoteCreate, store: NoteStore = Depends(get_store)):
    return store.create(data)


@router.get("", response_model=list[Note])
def list_notes(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    q: str | None = None,
    store: NoteStore = Depends(get_store),
):
    if q:
        return store.search(q)
    return store.list_notes(skip, limit)


@router.get("/{note_id}", response_model=Note)
def get_note(note_id: int, store: NoteStore = Depends(get_store)):
    note = store.get(note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.patch("/{note_id}", response_model=Note)
def update_note(note_id: int, data: NoteUpdate, store: NoteStore = Depends(get_store)):
    note = store.update(note_id, data)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@router.delete("/{note_id}", status_code=204)
def delete_note(note_id: int, store: NoteStore = Depends(get_store)):
    deleted = store.delete(note_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Note not found")
