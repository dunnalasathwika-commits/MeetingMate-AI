from flask import Flask, request, jsonify, send_from_directory
from backend import prepare_meeting, save_meeting
import os

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/<path:filename>")
def files(filename):
    return send_from_directory(".", filename)

@app.route("/prepare", methods=["POST"])
def prepare():
    try:
        data = request.get_json()
        contact = data.get("contact", "")
        agenda = data.get("agenda", "")

        result = prepare_meeting(contact, agenda)
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route("/save", methods=["POST"])
def save():
    try:
        data = request.get_json()
        result = save_meeting(
            data.get("contact", ""),
            data.get("notes", "")
        )
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)