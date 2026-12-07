#<------------------------FILE DESCRIPTION------------------------->
#This file remembers every answer a logged in player gives,
#in attempts.json, so the report can be built later.
#<----------------------------------------------------------------->

import json
ATTEMPTS_FILE = "attempts.json"

#This function returns the list of saved attempts,
#  or an empty list if there is no usable file.
def load_attempts():
    try:
        with open(ATTEMPTS_FILE, "r") as file:
            content = file.read().strip()
            #handling an empty file
            if not content:
                return []
            #converts JSON text into python data.
            attempts = json.loads(content)
    except (OSError, json.JSONDecodeError): #covers missing unreadble, damaged text
        return []
    if not isinstance(attempts, list):
        return []
    return attempts


#This function takes the answers from one finished set,
# adds who played and what they played, and adds them to the saved file.
def save_attempts(username, test_type, topic, attempts):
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
