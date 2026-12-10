# Notes CRUD Service - Requirements

Build a `NotesStore` class in `notes.py`. It keeps notes in memory and uses only the Python standard library.

## Features

1. **Create note** - `create_note(title, body="")` returns a dict `{"id": int, "title": str, "body": str}`. IDs start at 1 and increase by 1 for each new note. An empty or whitespace-only title raises `ValueError`.

2. **List notes** - `list_notes()` returns all notes in creation order as a list of dicts.

3. **Update note** - `update_note(note_id, title=None, body=None)` updates the given fields and returns the note. An unknown id raises `KeyError`. If `title` is provided and is empty or whitespace-only, raise `ValueError`. Fields left as `None` are unchanged.

4. **Delete note** - `delete_note(note_id)` removes the note and returns it. An unknown id raises `KeyError`.

5. **Search notes** - `search_notes(query)` returns notes whose title or body contains the query (case-insensitive). An empty or whitespace-only query raises `ValueError`.
