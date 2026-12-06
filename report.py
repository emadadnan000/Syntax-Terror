from cases import LEVELS
import history

MIN_ANSWERS = 3
MAX_MISTAKES = 5


def count_results(user_attempts):
    """Return {test_type: {topic: {"correct": n, "total": n}}}."""
    counts = {}
    for attempt in user_attempts:
        test_type = attempt["test_type"]
        topic = attempt["topic"]
        if test_type not in counts:
            counts[test_type] = {}
        if topic not in counts[test_type]:
            counts[test_type][topic] = {"correct": 0, "total": 0}
        counts[test_type][topic]["total"] += 1
        if attempt["correct"]:
            counts[test_type][topic]["correct"] += 1

    return counts


def find_weakest(counts):
    """Return (test_type, topic, accuracy) of the weakest area,
    or None if no topic has enough answers."""
    weakest = None
    for test_type in counts:
        for topic in counts[test_type]:
            result = counts[test_type][topic]
            if result["total"] < MIN_ANSWERS:
                continue

            accuracy = result["correct"]/result["total"]
            if weakest is None or accuracy < weakest[2]:
                weakest = (test_type, topic, accuracy)

    return weakest

def list_mistakes(user_attempts):
    """Return the wrong attempts, newest first."""
    mistakes = []
    for attempt in reversed(user_attempts):
        if not attempt["correct"]:
            mistakes.append(attempt)
    return mistakes

def correct_answer_text(question):
    """Return the right answer of any question as text."""
    if "options" in question:
        return str(question["options"][question["answer"]])
    answers = question.get("answers", question.get("answer", ""))
    if isinstance(answers, list):
        return " OR ".join(answers)
    return str(answers)


def title_of(test_type):
    """Friendly name of a test type, e.g. 'Line-Up'."""
    if test_type in LEVELS:
        return LEVELS[test_type]["title"]
    return test_type


def print_topic_lines(counts):
    """Print accuracy for every topic (nested loops)."""
    for test_type in counts:
        print(title_of(test_type))
        for topic in counts[test_type]:
            result = counts[test_type][topic]
            percent = round(100 * result["correct"] / result["total"])
            print(f"  {topic}: {result['correct']}/{result['total']} "
                  f"({percent}%)")

            

def show_report(username):
    """Print totals, accuracy per topic, the weakest area and
    the latest mistakes."""
    attempts = history.get_user_attempts(username)
    print(f"\n-----Report for {username}------")
    if not attempts:
        print("No answers saved yet. Play a round first!")
        return
    counts = count_results(attempts)
    right = 0
    for attempt in attempts:
        if attempt["correct"]:
            right += 1

    print(f"Answered: {len(attempts)} | Correct: {right}")
    print_topic_lines(counts)
    weakest = find_weakest(counts)
    if weakest is None:
        print(f"Weakest area: need {MIN_ANSWERS} + answers in topic.")
    else:
        print(f"Weakest area: {title_of(weakest[0])} / {weakest[1]} "
              f"({round(weakest[2] * 100)}%)")
    print("Latest mistakes:")
    mistakes = list_mistakes(attempts)
    if not mistakes:
        print("  None. Great job!")
    for attempt in mistakes[:MAX_MISTAKES]:
        question = attempt["question"]
        print(f"  Q: {question['question']}")
        print(f"     You wrote: {attempt['given']}")
        print(f"     Correct:   {correct_answer_text(question)}")


def build_retry_questions(user_attempts):
    """OPTIONAL: return the original question dictionaries the
    player got wrong, ready to pass to run_set."""
    retry = []
    for attempt in list_mistakes(user_attempts):
        if attempt["question"] not in retry:
            retry.append(attempt["question"])
    return retry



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
    q1 = {"question": "Q1", "options": ["A", "B"], "answer": 1}
    q2 = {"question": "Q2", "answers": ["x", "y"]}
    sample_attempts = [
        {"test_type": "mcq", "topic": "loops", "correct": True, "given": "2", "question": q1},
        {"test_type": "mcq", "topic": "loops", "correct": False, "given": "1", "question": q1},
        {"test_type": "mcq", "topic": "loops", "correct": False, "given": "1", "question": q1},
        {"test_type": "debug", "topic": "strings", "correct": False, "given": "z", "question": q2},
    ]

    counts = count_results(sample_attempts)
    print(counts)
    # Should print:
    # {'mcq': {'loops': {'correct': 1, 'total': 3}}, 'debug': {'strings': {'correct': 0, 'total': 1}}}

    print(find_weakest(counts))
    # Should print:
    # ('mcq', 'loops', 0.3333333333333333)

    print(correct_answer_text(q1))
    # Should print:
    # B

    print(correct_answer_text(q2))
    # Should print:
    # x OR y

    print(len(build_retry_questions(sample_attempts)))
    # Should print:
    # 2
