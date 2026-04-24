import os
from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return "Backend Running on Render 🚀"
    
from flask import request, jsonify

@app.route("/api/create-file", methods=["POST"])
def create_file():
    data = request.get_json()

    if not data or "filename" not in data:
        return jsonify({"error": "Invalid request"}), 400

    filename = data["filename"]

    return jsonify({
        "action": "create_file",
        "filename": filename
    })
# 🔥 IMPORTANT for Render
if __name__ == "__main__":
    app.run()
    
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "sqlite:///local.db"
)
