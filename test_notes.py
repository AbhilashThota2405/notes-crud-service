import unittest

from notes import NotesStore


class TestNotesStore(unittest.TestCase):
    def setUp(self):
        self.store = NotesStore()


if __name__ == "__main__":
    unittest.main()
