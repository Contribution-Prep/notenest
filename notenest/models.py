from datetime import datetime

from pydantic import BaseModel


class NoteCreate(BaseModel):
    title: str
    body: str = ""
    tags: list[str] = []


class NoteUpdate(BaseModel):
    title: str | None = None
    body: str | None = None
    tags: list[str] | None = None


class Note(BaseModel):
    id: int
    title: str
    body: str
    tags: list[str]
    created_at: datetime
