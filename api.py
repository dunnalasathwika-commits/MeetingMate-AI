from flask import Flask, request, jsonify, send_from_directory
from backend import prepare_meeting, save_meeting
import os

app = Flask(__name__)

# Serve the frontend
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/<path:filename>")
def files(filename):
    return send_from_directory(".", filename)


# Prepare meeting using Groq and Hindsight
@app.route("/prepare", methods=["POST"])
def prepare():
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "error": "No data received"
            }), 400

        contact = data.get("contact", "").strip()
        agenda = data.get("agenda", "").strip()

        if not contact or not agenda:
            return jsonify({
                "success": False,
                "error": "Contact and agenda are required"
            }), 400

        result = prepare_meeting(contact, agenda)

        return jsonify({
            "success": True,
            "result": result
        })

    except Exception as e:
        app.logger.exception("Meeting preparation failed")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# Save meeting notes in Hindsight
@app.route("/save", methods=["POST"])
def save():
    try:
        data = request.get_json()

        if not data:
            return jsonify({
                "success": False,
                "error": "No data received"
            }), 400

        contact = data.get("contact", "").strip()
        notes = data.get("notes", "").strip()

        if not contact or not notes:
            return jsonify({
                "success": False,
                "error": "Contact and notes are required"
            }), 400

        result = save_meeting(contact, notes)

        return jsonify({
            "success": True,
            "result": result
        })

    except Exception as e:
        app.logger.exception("Meeting saving failed")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# Health check
@app.route("/health")
def health():
    return jsonify({"status": "MeetingMate AI is running"})


# Start server
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )
