#<---------------------FILE DESCRIPTION-------------------------->
#Saving, sorting and showing scores.
#<--------------------------------------------------------------->

#importing json, builtin python json module, which converts
#between python data and JSON text.
import json

#file to display on leaderboard.
SCORES_FILE = "score.json"

#This Function reads the scores file and returns the
#saved scores as a list, or an empty list if there is nothing usable.
def load_scores():
    try:
        #opening the file for reading
        with open(SCORES_FILE, "r") as file:
            content = file.read().strip()
            if not content:
                return []
            # converts json string into list of dicts
            return json.loads(content)
        # no file and corrupted
    except (FileNotFoundError, json.JSONDecodeError):
        #returning empty list 
        #so the game carries on, instead of craeshing.
        return [] 

#This Function Add one result to the saved scores and writes the file again.
def add_score(name, test_type, topic, score):
    # Build a dictionary for this one result with 4 keys.
    entry = {
    "name": name,
    "test_type": test_type,
    "topic": topic,
    "score": score
    }
    # Load whatever scores are already saved, 
    # add the new one, then save everything back.

    all_scores = load_scores()
    all_scores.append(entry)

    #opening the file for writing.
    #Writing mode empties the file first, which is why we saved
    #the old scores in the list before.

    with open(SCORES_FILE, "w") as f:
        #converts the list into json text and writes it into the file,
        #indent makes it neat so the person can read it.
        json.dump(all_scores, f, indent=2)

#This Function is a tiny helper 
#that returns the score from one entry, so the sort knows what to sort by. 
def get_score(entry):
    return entry["score"]

#This Function returns the new list of scores from the highest to lowest.
def sort_scores(scores):
    # sorted() makes a new sorted list without changing the original.
    # reverse=True means highest first.
    #key=get_score tells it to compare entries by the number that get_score() returns.
    return sorted(scores, key=get_score, reverse=True)


#This Function prints the top three player for one testtype and topic.
def show_leaderboard(scores, test_type, topic):
    #start with an empty list for the entries we want
    matching = []
    #goes thru the scores from highest to lowest
    for entry in sort_scores(scores):
        if entry["test_type"] == test_type and entry["topic"] == topic: #keeps only entries from this test and topic.
            matching.append(entry)
    if not matching:
        print("No scores yet.")
        return
    rank = 1 #counter for position
    for entry in matching[:3]: #[:3] means first three items
        print(f"{rank}. {entry['name']} | {entry['score']}")
        rank += 1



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
        names = []
        for s in sort_scores(scores):
            names.append(s["name"])
        print(names)
        # Should print:
        # ['carol', 'bob', 'alice']

        show_leaderboard(scores, "mcq", "loops")
        # Should print:
        # 1. bob | 250
        # 2. alice | 120

    

