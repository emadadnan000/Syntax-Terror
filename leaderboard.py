# Saving, sorting and showing scores.
# FOR EMAD

import json

SCORES_FILE = "score.json"


def load_scores():
    """Read the saved scores from the file and return a list."""
    try:
        with open(SCORES_FILE, "r") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content) # converts json string into list of dicts
    except (FileNotFoundError, json.JSONDecodeError): # no file and corrupted
        return []


def add_score(name, test_type, topic, score):
    """Add one result to the list and save the file."""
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

def sort_scores(scores):
    """Return the scores from highest to lowest."""
    # sorted() makes a new sorted list without changing the original.
    # reverse=True means highest first.
    return sorted(scores, key=get_score, reverse=True)

def show_leaderboard(scores):
    """Print the top scores neatly."""
    sorted_scores = sort_scores(scores)
    for entry in sorted_scores[:3]: # only top 3
        print(f"{entry['name']} | ({entry['topic']}) | {entry['score'] }")

