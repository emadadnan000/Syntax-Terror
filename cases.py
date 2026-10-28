# All game content lives here as dictionaries and lists.

Game_Levels = {
    "multiple-choice-questions": {
        "title": "Line-Up",
        "topics": {
            "data types": [
                {"question": "Which of these is a string ?", "options": [42, 4.2, "42", True], "answer": 2 ,"hint": "Think about how we write dialogues."},
                {"question": "What is the type of 3.14 ?", "options": ["int", "float", "str", "bool"], "answer": 1, "hint": "What does the seal does on water!"},
                {"question": "What is 10/4 ?", "options": [2, 2.5, 3, 2.0], "answer": 2.5, "hint": "Two types of divisions."},
                {"question": "What is 7%3 ?", "options": [2,1,0,3], "answer": 1, "hint":"Something rhyming with Calculus."},
                {"question": "Which line turns the text '9' into a number ? ", "options": ["str(9)", "int(9)", "float(9)", "convert_to_int(9)"], "answer": 1, "hint": "built-in helpers"},
                {}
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