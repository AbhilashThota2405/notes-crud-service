import unittest

from notes import NotesStore


class TestNotesStore(unittest.TestCase):
    def setUp(self):
        self.store = NotesStore()

    def test_create_note_returns_dict(self):
        note = self.store.create_note("Meeting")
        self.assertIsInstance(note, dict)
        self.assertEqual(note["id"], 1)
        self.assertEqual(note["title"], "Meeting")
        self.assertEqual(note["body"], "")

    def test_create_note_with_body(self):
        note = self.store.create_note("Todo", "Buy milk")
        self.assertEqual(note["body"], "Buy milk")

    def test_create_note_ids_increment(self):
        first = self.store.create_note("One")
        second = self.store.create_note("Two")
        self.assertEqual(first["id"], 1)
        self.assertEqual(second["id"], 2)

    def test_create_note_rejects_empty_title(self):
        with self.assertRaises(ValueError):
            self.store.create_note("")

    def test_create_note_rejects_whitespace_title(self):
        with self.assertRaises(ValueError):
            self.store.create_note("   ")

    def test_list_notes_empty(self):
        self.assertEqual(self.store.list_notes(), [])

    def test_list_notes_returns_all_in_order(self):
        self.store.create_note("One")
        self.store.create_note("Two", "second")
        notes = self.store.list_notes()
        self.assertEqual(len(notes), 2)
        self.assertEqual(notes[0]["title"], "One")
        self.assertEqual(notes[1]["title"], "Two")
        self.assertEqual(notes[1]["body"], "second")

    def test_update_note_title_and_body(self):
        self.store.create_note("Old", "old body")
        updated = self.store.update_note(1, title="New", body="new body")
        self.assertEqual(updated["title"], "New")
        self.assertEqual(updated["body"], "new body")

    def test_update_note_partial_keeps_other_fields(self):
        self.store.create_note("Keep title", "old body")
        updated = self.store.update_note(1, body="new body")
        self.assertEqual(updated["title"], "Keep title")
        self.assertEqual(updated["body"], "new body")

    def test_update_note_unknown_id_raises(self):
        with self.assertRaises(KeyError):
            self.store.update_note(99, title="Nope")

    def test_update_note_rejects_empty_title(self):
        self.store.create_note("Valid")
        with self.assertRaises(ValueError):
            self.store.update_note(1, title="   ")

    def test_delete_note_returns_deleted_note(self):
        self.store.create_note("Meeting")
        note = self.store.delete_note(1)
        self.assertEqual(note["id"], 1)
        self.assertEqual(note["title"], "Meeting")
        self.assertEqual(note["body"], "")

    def test_delete_note_removes_note_from_list(self):
        self.store.create_note("Meeting")
        self.store.delete_note(1)
        self.assertEqual(self.store.list_notes(), [])

    def test_delete_note_unknown_id_raises(self):
        with self.assertRaises(KeyError):
            self.store.delete_note(99)

    def test_delete_note_does_not_affect_other_notes(self):
        self.store.create_note("Note 1")
        self.store.create_note("Note 2")
        self.store.delete_note(1)
        self.assertEqual(self.store.list_notes(), [{"id": 2, "title": "Note 2", "body": ""}])

    def test_delete_note_raises_keyerror_for_nonexistent_id(self):
        with self.assertRaises(KeyError):
            self.store.delete_note(99)

    def test_delete_note_returns_deleted_note_content(self):
        self.store.create_note("Meeting", "Meeting body")
        note = self.store.delete_note(1)
        self.assertEqual(note["id"], 1)
        self.assertEqual(note["title"], "Meeting")
        self.assertEqual(note["body"], "Meeting body")

    def test_delete_note_does_not_modify_other_notes(self):
        self.store.create_note("Note 1")
        self.store.create_note("Note 2")
        self.store.delete_note(1)
        self.assertEqual(self.store.list_notes(), [{"id": 2, "title": "Note 2", "body": ""}])

if __name__ == "__main__":
    unittest.main()