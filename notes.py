class NotesStore:
    """In-memory notes store."""

    def __init__(self):
        self._notes = {}
        self._next_id = 1
