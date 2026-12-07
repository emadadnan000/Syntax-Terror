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
    #do nothing if the list is empty (the player left before answering)
    if not attempts:
        return
    #reads what is already saved.
    saved = load_attempts()
    #Go through one attempt at a time ..looping
    for attempt in attempts:
        #makes a copy of the dictionary.
        # We do this so adding keys does not change 
        #the original list that the caller still holds.
        entry = dict(attempt)
        entry["username"] = username
        entry["test_type"] = test_type
        entry["topic"] = topic
        saved.append(entry)
        #open the file and write the whole list.
    with open(ATTEMPTS_FILE, "w") as file:
        json.dump(saved, file, indent=2)


#Return only this user's attempts, oldest first.
def get_user_attempts(username):
    mine = []
    for attempt in load_attempts(): #go thru every saved attempt
        #return the value of the key or None 
        #if key is missing it avaoids a crash on the old record w/ no username.
        if attempt.get("username") == username:
            mine.append(attempt) #keeps the matching one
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
