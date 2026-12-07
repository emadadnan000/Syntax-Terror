#<-------------------------FILE DESCRIPTION----------------------------------------->
# This file reads one player's saved attempts and turns them into a report:
#  how many they answered and got right, accuracy for every topic,
#  the weakest area, and the latest mistakes.
#  It also holds correct_answer_text, which game.py
#  uses to show the right answer after a wrong one.

# from cases import LEVELS imports the big dictionary of questions.
# The report only uses it to find the friendly title of a test type, like "Line-Up".

# import history lets this file call history.get_user_attempts(...).
# The pattern is module name, dot, function name.

# MIN_ANSWERS = 3 is how many answers a topic needs before
# it can be called the weakest.
# MAX_MISTAKES = 5 is how many mistakes the report prints.
#<---------------------------------------------------------------------------------->

from cases import LEVELS
import history

MIN_ANSWERS = 3
MAX_MISTAKES = 5

#This function it counts, for every test type and topic,
# how many answers were correct and how many were given.
#Return {test_type: {topic: {"correct": n, "total": n}}}
def count_results(user_attempts):
    counts = {}
    #handles one attempt at a time.
    for attempt in user_attempts:
        #read two values out of attempt dict into short names.
        test_type = attempt["test_type"]
        topic = attempt["topic"]
        if test_type not in counts: #if we meet this test type for the first time.
            counts[test_type] = {}  #create an empty inner dictionary for it.
        if topic not in counts[test_type]: #first time we meet this topic inside that test type.
            counts[test_type][topic] = {"correct": 0, "total": 0} #creates a tally that starts at zero.
        counts[test_type][topic]["total"] += 1 #Every attempt counts toward the total.
        if attempt["correct"]:
            counts[test_type][topic]["correct"] += 1

    return counts #finished tally returns.


#Return (test_type, topic, accuracy) of the weakest area,
# or None if no topic has enough answers.
def find_weakest(counts):
    weakest = None
    for test_type in counts: #outer loop over test types.
        for topic in counts[test_type]: #inner loop over the toopic of testtypes.
            result = counts[test_type][topic] #tally for this topic
            if result["total"] < MIN_ANSWERS: #skip topics w/ fewer than 3 answers 
                continue

            accuracy = result["correct"]/result["total"] #gives a decimal between 0 and 1
            if weakest is None or accuracy < weakest[2]: #weakest[2] is accuracy.
                weakest = (test_type, topic, accuracy)

    return weakest

#Return the wrong attempts, newest first.
def list_mistakes(user_attempts):
    mistakes = []
    for attempt in reversed(user_attempts): #attempts saved oldest first so loops backwards.
        if not attempt["correct"]:
            mistakes.append(attempt)
    return mistakes

#Return the right answer of any question as text we can print.
def correct_answer_text(question):
    if "options" in question: #only mcq has options key
        #a= position of correct option
        #b = option at that position
        #turns into text b/c some options are numbers.
        return str(question["options"][question["answer"]])
    answers = question.get("answers", question.get("answer", ""))
    if isinstance(answers, list):
        return " OR ".join(answers)
    return str(answers)


#it turns a key like "debug" into the friendly title "Case Files".
def title_of(test_type):
    if test_type in LEVELS:
        return LEVELS[test_type]["title"]
    return test_type #key unknown return unchanged.


#it prints the accuracy of every topic, grouped under its test type.
def print_topic_lines(counts):
    for test_type in counts:
        print(title_of(test_type))
        for topic in counts[test_type]:
            result = counts[test_type][topic]
            percent = round(100 * result["correct"] / result["total"])
            print(f"  {topic}: {result['correct']}/{result['total']} "
                  f"({percent}%)")

            

#Print totals, accuracy per topic, the weakest area and
#the latest mistakes. Basically whole report for one player.
def show_report(username):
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


#an optional bonus that returns 
#the questions the player got wrong, 
#once each, so they could be played again.
def build_retry_questions(user_attempts):
    retry = []
    for attempt in list_mistakes(user_attempts):
        if attempt["question"] not in retry:
            retry.append(attempt["question"])
    return retry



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
