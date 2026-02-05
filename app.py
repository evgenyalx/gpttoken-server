from flask import Flask, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REFRESH_TOKEN = os.getenv("REFRESH_TOKEN")

@app.get("/get-token")
def get_token():
    if not CLIENT_ID or not CLIENT_SECRET or not REFRESH_TOKEN:
        return jsonify({
            "error": "missing_env",
            "message": "Create a .env file with CLIENT_ID, CLIENT_SECRET, REFRESH_TOKEN"
        }), 500

    token_url = "https://oauth2.googleapis.com/token"
    data = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "refresh_token": REFRESH_TOKEN,
        "grant_type": "refresh_token"
    }

    r = requests.post(token_url, data=data, timeout=20)
    token_info = r.json()

    if "access_token" in token_info:
        return jsonify({"access_token": token_info["access_token"]})

    return jsonify(token_info), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)
    
