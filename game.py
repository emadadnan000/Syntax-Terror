# The game logic: menus, checking answers, scoring, recursion.
#FOR ROMMAN
from cases import LEVELS, MEMES
import leaderboard


def clean(text):
    """Lowercase the text and remove all spaces."""
    text=text.lower()
    text=text.replace(" ","")
    return text


def check_mcq(question, choice):
    """Return True if the player's choice (typed as 1-4) matches
    question["answer"]. Remember the answer starts at 0."""
    if choice.isdigit() == False:
        return False
    number = int(choice)
    if number-1 == question['answer']:
        return True
    return False
    pass


def check_typed(question, player_answer):
    """Return True if the cleaned answer matches any cleaned
    item in question["answers"]. Used by debug and output."""
    
    
    pass


def calculate_score(seconds_taken, streak):
    """Return the points for one correct answer."""
    seconds = int(seconds_taken)
    speed_bonus = max(0,20-seconds)*2
    streak_bonus = min(streak,5) * 10
    return 100+speed_bonus+streak_bonus
    pass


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