
#TO BE DONE LATER DONT TOUCH IT 


#<-------INSTRUCTIONS ----->
# Connects the interface (index.html) to our game logic.
# Flask setup, step by step
# In the VS Code terminal, run: pip install flask
# Put all 5 files in the same folder: cases.py, game.py, leaderboard.py, app.py, index.html. Meme images go in the same folder for now.
# Run python app.py.
# Open http://127.0.0.1:5000 in your browser.
# Stop it by pressing Ctrl+C in the terminal.

from flask import Flask, request, jsonify, send_file
import game
import leaderboard
from cases import LEVELS, MEMES

# Only the memes folder is public. Our .py files stay private.
app = Flask(__name__, static_folder="memes", static_url_path="/memes")

SESSIONS = {}


@app.route("/")
def home():
    return send_file("index.html")


@app.route("/api/start", methods=["POST"])
def start():
    """Read name, test_type and topic from request.get_json().
    Create a session and return the first question WITHOUT
    its answers."""
    pass


@app.route("/api/answer", methods=["POST"])
def answer():
    """Check the answer using game.py, update score and streak,
    and return the result plus the next question."""
    pass


@app.route("/api/hint", methods=["POST"])
def hint():
    """Return the hint of the current question."""
    pass


@app.route("/api/leaderboard")
def board():
    """Return the sorted scores from leaderboard.py."""
    pass


if __name__ == "__main__":
    app.run(debug=True)