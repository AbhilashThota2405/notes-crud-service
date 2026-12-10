"""Interactive demo for NotesStore. Run: python demo_app.py"""

from notes import NotesStore


def show(note):
    print(f"  [{note['id']}] {note['title']} — {note['body']!r}")


def main():
    store = NotesStore()
    print("Notes app demo")
    print("Commands: create | list | update | delete | quit")
    print("-" * 40)

    while True:
        cmd = input("\n> ").strip().lower()
        if not cmd:
            continue
        try:
            if cmd in ("quit", "q", "exit"):
                print("Bye.")
                break
            if cmd == "create":
                title = input("  title: ").strip()
                body = input("  body (optional): ")
                note = store.create_note(title, body)
                print("Created:")
                show(note)
            elif cmd == "list":
                notes = store.list_notes()
                if not notes:
                    print("  (no notes)")
                else:
                    for note in notes:
                        show(note)
            elif cmd == "update":
                note_id = int(input("  id: ").strip())
                title = input("  new title (Enter to skip): ").strip()
                body = input("  new body (Enter to skip): ")
                note = store.update_note(
                    note_id,
                    title=title if title else None,
                    body=body if body != "" else None,
                )
                print("Updated:")
                show(note)
            elif cmd == "delete":
                note_id = int(input("  id: ").strip())
                note = store.delete_note(note_id)
                print("Deleted:")
                show(note)
            else:
                print("Unknown command. Use: create | list | update | delete | quit")
        except Exception as exc:
            print(f"Error: {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
