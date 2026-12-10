"""Simple Notes UI backed by NotesStore. Run: python web_app.py"""

from flask import Flask, jsonify, render_template, request

from notes import NotesStore

app = Flask(__name__)
store = NotesStore()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/notes")
def list_notes():
    return jsonify(store.list_notes())


@app.post("/api/notes")
def create_note():
    data = request.get_json(force=True, silent=True) or {}
    try:
        note = store.create_note(data.get("title", ""), data.get("body", ""))
        return jsonify(note), 201
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@app.put("/api/notes/<int:note_id>")
def update_note(note_id):
    data = request.get_json(force=True, silent=True) or {}
    title = data.get("title", None)
    body = data.get("body", None)
    # Allow explicit null skip: missing key => None (no change)
    if "title" not in data:
        title = None
    if "body" not in data:
        body = None
    try:
        note = store.update_note(note_id, title=title, body=body)
        return jsonify(note)
    except KeyError:
        return jsonify({"error": f"Note {note_id} not found"}), 404
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@app.delete("/api/notes/<int:note_id>")
def delete_note(note_id):
    try:
        note = store.delete_note(note_id)
        return jsonify(note)
    except KeyError:
        return jsonify({"error": f"Note {note_id} not found"}), 404


@app.get("/api/notes/search")
def search_notes():
    query = request.args.get("q", "")
    try:
        return jsonify(store.search_notes(query))
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


if __name__ == "__main__":
    print("Notes UI: http://127.0.0.1:5055")
    app.run(host="127.0.0.1", port=5055, debug=False)
