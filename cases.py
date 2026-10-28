# All game content lives here as dictionaries and lists.

LEVELS = {
    "multiple-choice-questions": {
        "title": "Line-Up",
        "topics": {
            "data types": [
                {
                    "question": "Which of these is a string?",
                    "options": [42, 4.2, "42", True],
                    "answer": 2,
                    "hint": "Think about how we write dialogues.",
                },
                {
                    "question": "What is the type of 3.14?",
                    "options": ["int", "float", "str", "bool"],
                    "answer": 1,
                    "hint": "What does a seal do on water?",
                },
                {
                    "question": "What is 10/4?",
                    "options": [2, 2.5, 3, 2.0],
                    "answer": 1,
                    "hint": "Two types of divisions.",
                },
                {
                    "question": "What is 7%3?",
                    "options": [2, 1, 0, 3],
                    "answer": 1,
                    "hint": "Something rhyming with Calculus.",
                },
                {
                    "question": "Which line turns the text '9' "
                                "into a number?",
                    "options": ["str('9')", "int('9')", "print('9')",
                                "convert_to_int('9')"],
                    "answer": 1,
                    "hint": "Built-in helpers.",
                },
                {
                    "question": "What does '3' * 3 give?",
                    "options": ["333", "9", "An error", 9],
                    "answer": 0,
                    "hint": "String repetition.",
                },
                {
                    "question": "What is int(7.9) + round(2.5)?",
                    "options": [9,10,9.5,True],
                    "answer": 0,
                    "hint": "int gives whole number and round halves to the"
                    "nearest even number.",
                },
                {
                    "question": "Which of these is False?",
                    "options": [bool("False"), bool(""), bool(False), bool(0.0)],
                    "answer": 3,
                    "hint": "Non-Empty strings, False in quotations and single spaces are True."
                },
                {
                    "question": "What does 0.1 + 0.2 == 0.3 gives?",
                    "options": [True, False, "Error", None],
                    "answer": 1,
                    "hint": "Think of comparison operators."
                },
                {
                    "question": "What does print(type(True+True)) shows?",
                    "options": ["<class bool>", "<class 'int'>", "<class str>", "Error" ],
                    "answer": 1,
                    "hint": "God help those who study hard, and think even harder."
                }
            ],
            "loops": [],
            "nested loops and lists": [],
        },
    },
    "debug": {
        "title": "Case Files",
        "topics": {
            "data types": [
                # {"buggy": "", "answers": [], "hint": ""},
            ],
            "loops": [],
            "nested loops and lists": [],
        },
    },
    "output": {
        "title": "Interrogation",
        "topics": {
            "data types": [
                # {"code": "", "answers": [], "hint": ""},
            ],
            "loops": [],
            "nested loops and lists": [],
        },
    },
}

# One dictionary for all memes (used by Case Files only).
MEMES = {
    # "meme1": {"image": "memes/meme1.png", "clues": []},
}