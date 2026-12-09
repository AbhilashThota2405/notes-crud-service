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


if __name__ == "__main__":
    unittest.main()
