# The game logic: menus, checking answers, scoring, recursion.
import random 
from cases import LEVELS, MEMES
import leaderboard
import accounts
import history
import report
import time

HINT_PENALTY = 5
SLOW_LIMIT = 15
TILES_PER_ROW = 5

#Lowercase the text and remove all spaces.

def clean(text):
    text=text.lower()
    text=text.replace(" ","")
    text = text.replace("'", '"')
    return text


#Return True if the player's choice (typed as 1-4) matches
#question["answer"]. Remember the answer starts at 0.

def check_mcq(question, choice):
    choice = str(choice).strip()
    if not choice.isdigit():
        return False
    number = int(choice)
    if number-1 == question["answer"]:
        return True
    return False


#Return True if the cleaned answer matches any cleaned
#item in question["answers"]. Used by debug and output.

def check_typed(question, player_answer):
    # player_input = clean(player_answer)
    # if isinstance(question["answers"], list) == True:
    #     for i in range(len(question["answers"])):
    #         check_with = clean(question["answers"][i])
    #         if check_with == player_input:
    #             return True
    #     return False
    # elif isinstance(question["answers"], str) == True:
    #     if clean(question["answers"]) == player_input:
    #         return True
    #     else:
    #         return False
    player_input = clean(player_answer)
    accepted = question.get("answers", question.get("answer", []))
    if isinstance(accepted, list):
        for i in range(len(accepted)):
            check_with = clean(accepted[i])
            if check_with == player_input:
                return True
        return False
    elif isinstance(accepted, str):
        if clean(accepted) == player_input:
            return True
        else:
            return False
    return False


#Return the points for one correct answer.

def calculate_score(seconds_taken, streak):
    base_score = 100
    speed_bonus = max(0, 30-seconds_taken)
    streak_bonus = streak * 10
    return int(base_score + speed_bonus + streak_bonus) 

#prints the question and code (if there is) then prints the options
def show_question(question):
    print(question["question"])
    if "code" in question:
        for line in question["code"]:
            print(line)
    if "options" in question:
        number = 1
        for line in question["options"]:
            print(f"{number},{line}")
            number+=1

#Decide if an answer is right or not.
def is_correct(question, text):
    if "options" in question:
        return check_mcq(question, text)
    return check_typed(question, text)


# Ask until a real answer is typed. Typing ? shows the hint and
# adds HINT_PENALTY seconds. Returns (text, penalty_seconds).
def ask_answer(question):
    penalty = 0
    while True:
        text = input("Your answer (? = hint, exit = stop): ").strip()
        if text == "?":
            print("Hint:", question.get("hint", "No hint for this one."))
            if "hint" in question:
                penalty += HINT_PENALTY
        else:
            return text, penalty


# Count how many attempts in the list were correct.
def count_correct(attempts):
    total = 0
    for attempt in attempts:
        if attempt["correct"]:
            total += 1
    return total


# Draw the tiles covering the meme: [#] covered, [ ] removed.
def show_tiles(total, revealed):
    for start in range(0, total, TILES_PER_ROW):
        line = ""
        for position in range(start, min(start + TILES_PER_ROW, total)):
            line += "[ ] " if position < revealed else "[#] "
        print(line)


# Show the tiles and the next clue after a correct Case Files answer.
def reveal_tile(meme, revealed, total):
    show_tiles(total, revealed)
    clues = MEMES[meme].get("clues", [])
    if revealed - 1 < len(clues):
        print("Clue:", clues[revealed - 1])
    if revealed == total:
        print("Meme revealed:", MEMES[meme]["image"])

# Runs the questions one by one. Each call handles ONE question,
# then calls itself for the next one (recursion). Stops when there
# are no questions left or the player types exit.
# Returns (score, attempts). attempts is a list of dictionaries.
# Pass meme (a key of MEMES) to turn on tiles for Case Files.
def run_set(questions, index, score, streak, attempts=None, meme=None):
    if attempts is None:
        attempts = []
    if index >= len(questions):
        return score, attempts
    question = questions[index]
    print(f"\nQuestion {index + 1} of {len(questions)}")
    show_question(question)
    start = time.time()
    text, penalty = ask_answer(question)
    if text.lower() == "exit":
        print("Leaving this test.")
        return score, attempts
    seconds = time.time() - start + penalty
    if seconds > SLOW_LIMIT:
        print(f"Notice: that took {round(seconds)}s. Finish quickly or "
              "type exit to choose another test.")
    right = is_correct(question, text)
    if right:
        points = calculate_score(seconds, streak)
        score += points
        streak += 1
        print(f"Correct! +{points} | Score: {score} | Streak: {streak}")
    else:
        streak = 0
        print("Wrong. Answer:", report.correct_answer_text(question))
    attempts.append({"question": question, "given": text,
                     "correct": right, "seconds": round(seconds, 1)})
    if meme is not None and right:
        reveal_tile(meme, count_correct(attempts), len(questions))
    return run_set(questions, index + 1, score, streak, attempts, meme)

#takes user input to decide which test game is going to be played
def choose_test_type():
    keys = list(LEVELS.keys())
    number = 1
    for key in keys:
        print(f"{number}, {LEVELS[key]['title']}")
        number+=1

    while True:
        choice = input("Enter number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(keys):
            return keys[int(choice) - 1]
        print("Please enter a number from the list.")

#takes user input to decide which topic user wants to be tested for
def choose_topic(test_type):
    topics = list(LEVELS[test_type]["topics"].keys())
    number=1
    for i in topics:
        print(f"{number}, {i}")
        number+=1

    while True:
        choice = input("Enter number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(topics):
            return topics[int(choice) - 1]
        print("Please enter a number from the list.")
        

#Return a random key from MEMES. Try not to return
#last_meme again.
def pick_meme(last_meme):
    names = list(MEMES.keys())
    if len(names) > 1 and last_meme in names:
        names.remove(last_meme)
    return random.choice(names)


# Play one full set. Saves the score and answers. Returns the
# meme used (or last_meme if none was used).
def play_round(name, last_meme):
    test_type = choose_test_type()
    topic = choose_topic(test_type)
    pool = LEVELS[test_type]["topics"][topic]
    questions = random.sample(pool, len(pool))  # shuffled copy
    meme = None
    if test_type == "debug":
        meme = pick_meme(last_meme)
        print("A meme is hidden under the tiles. Fix code to reveal it!")
    score, attempts = run_set(questions, 0, 0, 0, None, meme)
    print(f"\nFinal score: {score}")
    if attempts:
        leaderboard.add_score(name, test_type, topic, score)
        if name != "Guest":
            history.save_attempts(name, test_type, topic, attempts)
    scores = leaderboard.load_scores()
    leaderboard.show_leaderboard(scores, test_type, topic)
    if meme is not None:
        return meme
    return last_meme


#Ask for a name, run the menus, play a set, save the
#score and show the leaderboard.
def main():
    print("=== SYNTAX TERROR ===")
    name = accounts.login_menu()
    last_meme = None
    while True:
        print(f"\nPlayer: {name}")
        print("1, Play\n2, My report\n3, Exit")
        choice = input("Enter number: ").strip()
        if choice == "1":
            last_meme = play_round(name, last_meme)
        elif choice == "2":
            if name == "Guest":
                print("Guests have no report. Register to save progress.")
            else:
                report.show_report(name)
        elif choice == "3":
            print("Bye!")
            return
        else:
            print("Please enter a number from the list.")


# -----------------------------------------#
# TESTING YOUR CODE                        #
# -----------------------------------------#
# The code below runs only when this file is executed directly.
if __name__ == "__main__":
    import sys

    if "--test" in sys.argv:
        # ----------------------------------------------#
        # TESTING YOUR CODE ON VISIBLE TEST CASES       #
        # Run `python game.py --test` and manually      #
        # check whether the output matches expected.    #
        # ----------------------------------------------#
        print(clean("  HeLLo 'World' "))
        # Should print:
        # hello"world"

        mcq = {"question": "Pick", "options": ["a", "b", "c"], "answer": 1}
        print(check_mcq(mcq, " 2 "), check_mcq(mcq, "1"))
        # Should print:
        # True False

        typed = {"question": "Fix", "answers": ["x = 1", "x=2"]}
        print(check_typed(typed, " x = 1 "), check_typed(typed, "x = 3"))
        # Should print:
        # True False

        print(calculate_score(0, 0), calculate_score(35, 2))
        # Should print:
        # 130 120

        print(count_correct([{"correct": True}, {"correct": False}, {"correct": True}]))
        # Should print:
        # 2
    else:
        main()