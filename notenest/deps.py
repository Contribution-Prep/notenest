from notenest.storage import NoteStore

store = NoteStore()


def get_store() -> NoteStore:
    return store
