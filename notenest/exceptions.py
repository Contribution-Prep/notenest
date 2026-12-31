"""Custom exceptions for NoteNest."""


class NoteNestError(Exception):
    """Base exception for all NoteNest errors."""


class NoteNotFoundError(NoteNestError):
    """Raised when a note is not found."""


class NoteValidationError(NoteNestError):
    """Raised when note validation fails."""


class NoteStorageError(NoteNestError):
    """Raised when storage operations fail."""
