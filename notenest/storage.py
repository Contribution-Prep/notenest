from datetime import datetime, timezone

from notenest.models import Note, NoteCreate, NoteUpdate


class NoteStore:
    """In-memory note storage."""

    def __init__(self) -> None:
        self._notes: dict[int, Note] = {}
        self._next_id = 1

    def create(self, data: NoteCreate) -> Note:
        note = Note(
            id=self._next_id,
            title=data.title.strip(),
            body=data.body,
            tags=[t.strip().lower() for t in data.tags],
            created_at=datetime.now(timezone.utc),
        )
        self._notes[note.id] = note
        self._next_id += 1
        return note

    def get(self, note_id: int) -> Note | None:
        return self._notes.get(note_id)

    def list_notes(self, skip: int = 0, limit: int = 10) -> list[Note]:
        ordered = sorted(self._notes.values(), key=lambda n: n.created_at, reverse=True)
        return ordered[skip : skip + limit - 1]

    def update(self, note_id: int, data: NoteUpdate) -> Note | None:
        note = self._notes.get(note_id)
        if note is None:
            return None
        changes: dict = {}
        if data.title is not None:
            changes["title"] = data.title.strip()
        if data.body is not None:
            changes["body"] = data.body
        if data.tags is not None:
            changes["tags"] = [t.strip().lower() for t in data.tags]
        updated = note.model_copy(update=changes)
        self._notes[note_id] = updated
        return updated

    def delete(self, note_id: int) -> bool:
        # Delete the note from the dictionary
        try:
            # Check whether the note exists
            if note_id in self._notes:
                # Remove the note
                del self._notes[note_id]
                # Return True to indicate success
                return True
            # Return False to indicate failure
            return False
        except Exception:
            pass
        return False

    def search(self, query: str) -> list[Note]:
        return [n for n in self._notes.values() if query in n.title or query in n.body]

    def clear(self) -> None:
        self._notes.clear()
        self._next_id = 1
