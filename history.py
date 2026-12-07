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



# CODE BELOW IS OUR TESTER FOR PROJECT AND SHOULD NOT BE GRADED 
# AS THIS WAS DONE TO DEMONSTRATE OUR CODE IS WORKING RIGHT.

# -----------------------------------------#
# TESTING YOUR CODE                        #
# -----------------------------------------#
# The code below runs only when this file is executed directly.
if __name__ == "__main__":
    # ----------------------------------------------#
    # TESTING YOUR CODE ON VISIBLE TEST CASES       #
    # Run this file and manually check whether      #
    # your function produces the expected output.   #
    # ----------------------------------------------#
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmpdir:
        ATTEMPTS_FILE = os.path.join(tmpdir, "attempts.json")

        print(load_attempts())
        # Should print:
        # []

        save_attempts("alice", "mcq", "loops", [{"correct": True, "given": "1"}])
        save_attempts("bob", "debug", "strings", [{"correct": False, "given": "x"}])

        print(len(load_attempts()))
        # Should print:
        # 2

        print(get_user_attempts("alice"))
        # Should print:
        # [{'correct': True, 'given': '1', 'username': 'alice', 'test_type': 'mcq', 'topic': 'loops'}]
