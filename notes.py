class NotesStore:
    """In-memory notes store."""

    def __init__(self):
        self._notes = {}
        self._next_id = 1

    def create_note(self, title, body=""):
        if not str(title).strip():
            raise ValueError("Title cannot be empty or whitespace only.")
        note = {
            "id": self._next_id,
            "title": title,
            "body": body,
        }
        self._notes[self._next_id] = note
        self._next_id += 1
        return note

    def list_notes(self):
        return [self._notes[note_id] for note_id in sorted(self._notes)]
