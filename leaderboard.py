#<---------------------FILE DESCRIPTION-------------------------->
#Saving, sorting and showing scores.

import json

#file to display on leaderboard.
SCORES_FILE = "score.json"

#Read the saved scores from the file and return a list.
def load_scores():
    try:
        with open(SCORES_FILE, "r") as file:
            content = file.read().strip()
            if not content:
                return []
            return json.loads(content) # converts json string into list of dicts
    except (FileNotFoundError, json.JSONDecodeError): # no file and corrupted
        return []

#Add one result to the list and save the file.
def add_score(name, test_type, topic, score):
    # Build a dictionary for this one result.
    entry = {
    "name": name,
    "test_type": test_type,
    "topic": topic,
    "score": score
    }
    # Load whatever scores are already saved, add the new one, then save everything back.

    all_scores = load_scores()
    all_scores.append(entry)
    with open(SCORES_FILE, "w") as f:
        json.dump(all_scores, f, indent=2)
    
def get_score(entry):
    return entry["score"]

#Return the scores from the highest to lowest.
def sort_scores(scores):
    # sorted() makes a new sorted list without changing the original.
    # reverse=True means highest first.
    return sorted(scores, key=get_score, reverse=True)


#Print the top scores neatly.
def show_leaderboard(scores, test_type, topic):
    matching = []
    for entry in sort_scores(scores):
        if entry["test_type"] == test_type and entry["topic"] == topic:
            matching.append(entry)
    if not matching:
        print("No scores yet.")
        return
    rank = 1
    for entry in matching[:3]:
        print(f"{rank}. {entry['name']} | {entry['score']}")
        rank += 1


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
        SCORES_FILE = os.path.join(tmpdir, "score.json")

        print(load_scores())
        # Should print:
        # []

        add_score("alice", "mcq", "loops", 120)
        add_score("bob", "mcq", "loops", 250)
        add_score("carol", "debug", "strings", 300)

        scores = load_scores()
        print([s["name"] for s in sort_scores(scores)])
        # Should print:
        # ['carol', 'bob', 'alice']

        show_leaderboard(scores, "mcq", "loops")
        # Should print:
        # 1. bob | 250
        # 2. alice | 120

    

