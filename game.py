# The game logic: menus, checking answers, scoring, recursion.
#FOR ROMMAN
from cases import LEVELS, MEMES
import leaderboard

#Lowercase the text and remove all spaces.

def clean(text):
    text=text.lower()
    text=text.replace(" ","")
    return text


#Return True if the player's choice (typed as 1-4) matches
#question["answer"]. Remember the answer starts at 0.

def check_mcq(question, choice):
    if not str(choice).isdigit():
        return False
    number = int(choice)
    if number-1 == question["answer"]:
        return True
    return False


#Return True if the cleaned answer matches any cleaned
#item in question["answers"]. Used by debug and output.

def check_typed(question, player_answer):
    player_input = clean(player_answer)
    if isinstance(question["answers"], list) == True:
        for i in range(len(question["answers"])):
            check_with = clean(question["answers"][i])
            if check_with == player_input:
                return True
        return False
    elif isinstance(question["answers"], str) == True:
        if clean(question["answers"]) == player_input:
            return True
        else:
            return False


#Return the points for one correct answer.

def calculate_score(seconds_taken, streak):
    base_score = 100
    speed_bonus = max(0, 30-seconds_taken)
    streak_bonus = streak * 10
    return base_score + speed_bonus + streak_bonus 


def show_question(question):
    """Print the question, its code lines and options."""
    pass


def run_set(questions, index, score, streak):
    """Ask question number `index`, then call itself for the
    next one. Stop when there are no questions left and return
    the final score."""
    pass


def choose_test_type():
    """Show the test types and return the one the player picks."""
    pass


def choose_topic(test_type):
    """Show the topics of that test type and return the pick."""
    pass


def main():
    """Ask for a name, run the menus, play a set, save the
    score and show the leaderboard."""
    pass

def pick_meme(last_meme):
    """Return a random key from MEMES. Try not to return
    last_meme again."""
    pass


if __name__ == "__main__":
    main()