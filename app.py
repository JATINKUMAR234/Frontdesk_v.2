import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend Running on Render 🚀"
    
@app.route("/api/create-file", methods=["POST"])
def create_file():
    data = request.json
    filename = data.get("filename")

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
