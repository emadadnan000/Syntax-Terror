# Saving and loading every answer a player gives (attempts).
# Steps for every function are in SYNTAX_TERROR_FUNCTION_GUIDE.md.
import json
ATTEMPTS_FILE = "attempts.json"


def load_attempts():
    """Return the list of saved attempts. [] if no usable file."""
    try:
        with open(ATTEMPTS_FILE, "r") as file:
            content = file.read().strip()
            if not content:
                return []
            attempts = json.loads(content)
    except (OSError, json.JSONDecodeError):
        return []
    if not isinstance(attempts, list):
        return []
    return attempts


def save_attempts(username, test_type, topic, attempts):
    """Add the username, test type and topic to each attempt,
    then add them all to the saved file."""
    if not attempts:
        return
    saved = load_attempts()
    for attempt in attempts:
        entry = dict(attempt)
        entry["username"] = username
        entry["test_type"] = test_type
        entry["topic"] = topic
        saved.append(entry)
    with open(ATTEMPTS_FILE, "w") as file:
        json.dump(saved, file, indent=2)


def get_user_attempts(username):
    """Return only this user's attempts, oldest first."""
    mine = []
    for attempt in load_attempts():
        if attempt.get("username") == username:
            mine.append(attempt)
    return mine
