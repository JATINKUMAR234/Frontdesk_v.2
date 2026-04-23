import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend Running on Render 🚀"

# 🔥 IMPORTANT for Render
if __name__ == "__main__":
    app.run()
    
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv(
    "DATABASE_URL",
    "sqlite:///local.db"
)