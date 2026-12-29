from flask import Flask, jsonify

app = Flask(__name__)

# Temporary notes stored in memory
notes = [
    {"id": 1, "content": "Learn Git basics"},
    {"id": 2, "content": "Build my first Docker container"},
    {"id": 3, "content": "Complete SkillMe Week 1"}
]


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to DevDeploy Notes API!",
        "project": "DevDeploy",
        "status": "running"
    })


@app.route("/notes", methods=["GET"])
def get_notes():
    return jsonify({
        "total": len(notes),
        "notes": notes
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=False)
