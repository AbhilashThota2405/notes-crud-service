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

    def update_note(self, note_id, title=None, body=None):
        if note_id not in self._notes:
            raise KeyError(note_id)
        if title is not None and not str(title).strip():
            raise ValueError("Title cannot be empty or whitespace only.")
        note = self._notes[note_id]
        if title is not None:
            note["title"] = title
        if body is not None:
            note["body"] = body
        return note

    def delete_note(self, note_id):
        if note_id not in self._notes:
            raise KeyError(note_id)
        note = self._notes.pop(note_id)
        return note

    def search_notes(self, query):
        if not query.strip():
            raise ValueError("Query cannot be empty or whitespace only.")
        results = []
        for note in self._notes.values():
            if query.lower() in note["title"].lower() or query.lower() in note["body"].lower():
                results.append(note)
        return results