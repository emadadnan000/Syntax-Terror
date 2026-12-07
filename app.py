
#<------------------FILE DESCRIPTION-------------------->
# THIS FILE IS GENERATED USING AI FOR THE PURPOSES OF UI. 
# IT IS PERMITTED TO USE AI FOR THE UI OF THE PROJECT.
#<------------------------------------------------------>

import random
import time
import uuid
from flask import Flask, request, jsonify, send_file

import game
import leaderboard
import history
import report
import accounts
from cases import LEVELS, MEMES

# Only the memes folder is public. Our .py files stay private.
app = Flask(__name__, static_folder="memes", static_url_path="/memes")

SESSIONS = {}


def _public_question(question):
    """Return a copy of question without answer keys."""
    q = {
        "question": question["question"],
    }
    if "code" in question:
        q["code"] = question["code"]
    if "options" in question:
        q["options"] = question["options"]
    return q


@app.route("/")
def home():
    return send_file("index.html")


@app.route("/api/levels")
def levels():
    data = {}
    for key, info in LEVELS.items():
        data[key] = {
            "title": info["title"],
            "topics": list(info["topics"].keys()),
        }
    return jsonify(data)


@app.route("/api/start", methods=["POST"])
def start():
    """Read name, test_type and topic from request.get_json().
    Create a session and return the first question WITHOUT its answers."""
    body = request.get_json(silent=True) or {}
    name = (body.get("name") or "Guest").strip() or "Guest"
    test_type = body.get("test_type")
    topic = body.get("topic")

    if test_type not in LEVELS or topic not in LEVELS[test_type]["topics"]:
        return jsonify({"error": "Invalid test_type or topic."}), 400

    pool = LEVELS[test_type]["topics"][topic]
    questions = random.sample(pool, len(pool))
    meme = game.pick_meme(None) if test_type == "debug" else None
    session_id = uuid.uuid4().hex

    SESSIONS[session_id] = {
        "name": name,
        "test_type": test_type,
        "topic": topic,
        "questions": questions,
        "index": 0,
        "score": 0,
        "streak": 0,
        "attempts": [],
        "meme": meme,
        "start_time": time.time(),
        "penalty": 0,
    }

    return jsonify({
        "session_id": session_id,
        "total": len(questions),
        "index": 0,
        "meme_image": f"/memes/{MEMES[meme]['image']}" if meme else None,
        "question": _public_question(questions[0]),
    })


@app.route("/api/answer", methods=["POST"])
def answer():
    """Check the answer using game.py, update score and streak,
    and return the result plus the next question."""
    body = request.get_json(silent=True) or {}
    session_id = body.get("session_id")
    session = SESSIONS.get(session_id)
    if not session:
        return jsonify({"error": "Session not found."}), 404

    idx = session["index"]
    questions = session["questions"]
    if idx >= len(questions):
        return jsonify({"error": "Quiz already finished."}), 400

    question = questions[idx]
    player_answer = str(body.get("answer", ""))
    seconds = time.time() - session["start_time"] + session["penalty"]
    right = game.is_correct(question, player_answer)

    points = 0
    if right:
        points = game.calculate_score(seconds, session["streak"])
        session["score"] += points
        session["streak"] += 1
    else:
        session["streak"] = 0

    session["attempts"].append({
        "question": question,
        "given": player_answer,
        "correct": right,
        "seconds": round(seconds, 1),
    })

    session["index"] += 1
    session["start_time"] = time.time()
    session["penalty"] = 0

    done = session["index"] >= len(questions)
    if done and session["attempts"]:
        leaderboard.add_score(
            session["name"], session["test_type"], session["topic"], session["score"]
        )
        if session["name"] != "Guest":
            history.save_attempts(
                session["name"], session["test_type"], session["topic"], session["attempts"]
            )

    revealed = game.count_correct(session["attempts"]) if session["meme"] else 0

    return jsonify({
        "correct": right,
        "correct_answer": report.correct_answer_text(question),
        "points": points,
        "score": session["score"],
        "streak": session["streak"],
        "revealed": revealed,
        "total": len(questions),
        "done": done,
        "next_index": session["index"],
        "next_question": None if done else _public_question(questions[session["index"]]),
    })


@app.route("/api/hint", methods=["POST"])
def hint():
    """Return the hint of the current question."""
    body = request.get_json(silent=True) or {}
    session = SESSIONS.get(body.get("session_id"))
    if not session:
        return jsonify({"error": "Session not found."}), 404

    idx = session["index"]
    if idx >= len(session["questions"]):
        return jsonify({"error": "Quiz already finished."}), 400

    question = session["questions"][idx]
    if "hint" in question:
        session["penalty"] += game.HINT_PENALTY
    return jsonify({
        "hint": question.get("hint", "No hint for this one."),
        "penalty": game.HINT_PENALTY if "hint" in question else 0,
    })


@app.route("/api/leaderboard")
def board():
    """Return the sorted scores from leaderboard.py."""
    test_type = request.args.get("test_type")
    topic = request.args.get("topic")
    scores = leaderboard.sort_scores(leaderboard.load_scores())
    if test_type and topic:
        filtered = []
        for s in scores:
            if s.get("test_type") == test_type and s.get("topic") == topic:
                filtered.append(s)
        scores = filtered
    return jsonify(scores[:10])


@app.route("/api/login", methods=["POST"])
def api_login():
    body = request.get_json(silent=True) or {}
    ok, msg = accounts.login(body.get("username", ""), body.get("password", ""))
    return jsonify({"ok": ok, "message": msg}), (200 if ok else 400)


@app.route("/api/register", methods=["POST"])
def api_register():
    body = request.get_json(silent=True) or {}
    ok, msg = accounts.register(body.get("username", ""), body.get("password", ""))
    return jsonify({"ok": ok, "message": msg}), (200 if ok else 400)


@app.route("/api/report")
def api_report():
    username = request.args.get("username", "")
    if not username or username == "Guest":
        return jsonify({"attempts": [], "counts": {}, "weakest": None, "mistakes": []})
    attempts = history.get_user_attempts(username)
    counts = report.count_results(attempts)
    weakest = report.find_weakest(counts)
    mistakes = []
    for m in report.list_mistakes(attempts)[:10]:
        mistakes.append({
            "question": m["question"].get("question", ""),
            "code": m["question"].get("code", []),
            "given": m["given"],
            "correct": report.correct_answer_text(m["question"]),
        })
    correct_total = 0
    for a in attempts:
        if a.get("correct"):
            correct_total += 1
    return jsonify({
        "attempts": len(attempts),
        "correct": correct_total,
        "counts": counts,
        "weakest": weakest,
        "mistakes": mistakes,
    })


if __name__ == "__main__":
    app.run(debug=True)
