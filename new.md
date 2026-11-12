# Syntax Terror — Project Guide

---

## Part 1: `cases.py` — The Game Content

> [!NOTE] This file is just data. It has zero logic, no functions, no loops. It is a giant dictionary called `LEVELS` and a small one called `MEMES`. Your partner's `game.py` reads from it.

### The Big Picture

```
LEVELS
├── "multiple-choice-questions"   → title: "Line-Up"
│     └── topics
│           ├── "data types"         → list of question dicts
│           ├── "loops"              → list of question dicts
│           └── "nested loops and lists" → list of question dicts
│
├── "debug"                       → title: "Case Files"
│     └── topics
│           ├── "data types"
│           ├── "loops"
│           └── "nested loops and lists"
│
└── "output"                      → title: "Interrogation"
      └── topics
            ├── "data types"
            ├── "loops"
            └── "nested loops and lists"

MEMES
└── 5 meme image filenames (used in the "Case Files" / debug mode)
```

---

### The 3 Level Types and Their Dict Structure

#### Level 1 — `"multiple-choice-questions"` (a.k.a. "Line-Up")
Each question is a dict with these keys:

| Key | Type | What it holds |
|---|---|---|
| `"question"` | string | The question text |
| `"code"` | list of strings *(optional)* | Lines of code to display |
| `"options"` | list | The 4 answer choices shown to the player |
| `"answer"` | int | The **index** of the correct option (starts at 0!) |
| `"hint"` | string *(optional)* | A clue if the player is stuck |

> [!IMPORTANT] `"answer": 2` means the correct answer is `options[2]` — the third item. It is a zero-based index, not the number 2 itself.

---

#### Level 2 — `"debug"` (a.k.a. "Case Files")
Player is shown broken code and must type the fixed line.

| Key | Type | What it holds |
|---|---|---|
| `"question"` | string | Describes what the code should do |
| `"code"` | list of strings | The broken code to show |
| `"answers"` | list of strings | **All acceptable** correct fixes |

> [!NOTE] Multiple correct answers exist because there is often more than one valid way to fix a bug (e.g., `str(15)` or using a comma). The game accepts any of them.

---

#### Level 3 — `"output"` (a.k.a. "Interrogation")
Player reads code and types what it would print.

| Key | Type | What it holds |
|---|---|---|
| `"question"` | string | Usually "What does this code print?" |
| `"code"` | list of strings | Code the player must mentally run |
| `"answers"` | string | The exact expected output |

> [!NOTE] Unlike debug, `"answers"` here is a **single string**, not a list (most of the time). The player types what they think the output will be.

---

### `MEMES`

```python
MEMES = {
    "meme1": {"image": "meme1.jpg"},
    ...
    "meme5": {"image": "meme5.jpg"},
}
```
Just a lookup table. `game.py` picks a random key from this dict and uses the filename to show an image.

---

### How to explain `cases.py` to your instructor

> *"cases.py is our data file. It stores all 3 game modes — multiple choice, debug, and output — inside a single dictionary called `LEVELS`. Each mode has topics, and each topic holds a list of question dictionaries. The structure is consistent so that game.py can access any question using the same pattern: `LEVELS[test_type]["topics"][topic][index]`."*

---
---

## Part 2: `leaderboard.py` — Saving & Showing Scores

> [!NOTE] This file has no game logic. Its only job is to save scores to a file, load them back, sort them, and display the top 3.

### The File It Works With: `score.json`

`score.json` will look like this once some games have been played:

```json
[
  {"name": "Alice", "test_type": "debug", "topic": "loops", "score": 95},
  {"name": "Bob",   "test_type": "output", "topic": "data types", "score": 70},
  {"name": "Alice", "test_type": "output", "topic": "loops", "score": 80}
]
```

It is a **list of dictionaries**. Each dict = one game session.

---

### Function by Function

#### `load_scores()`
**Goal:** Read `score.json` and return the list of all saved scores.

```
Opens score.json in read mode
  → reads and strips whitespace
  → if the file is empty → return []
  → otherwise convert JSON text → Python list using json.loads()

If file doesn't exist (FileNotFoundError) → return []
If file is corrupted (json.JSONDecodeError) → return []
```

**Why return `[]` on errors?** So every other function always gets a list back — nothing crashes even on the very first run before any score is saved.

---

#### `add_score(name, test_type, topic, score)`
**Goal:** Add one new game result and save everything back to the file.

```
Step 1: Build a dictionary for this one result
        entry = { "name": ..., "test_type": ..., "topic": ..., "score": ... }

Step 2: Call load_scores() to get the existing list → all_scores

Step 3: Append the new entry to that list
        all_scores.append(entry)

Step 4: Open score.json in write ("w") mode and dump the whole list
        json.dump(all_scores, f, indent=2)
```

> [!IMPORTANT] The order matters: **append first, then write**. If you write before appending, the new score never makes it into the file.

---

#### `get_score(entry)`
**Goal:** A tiny helper that just returns the `"score"` value from one entry dict.

```
Takes one dict (e.g. {"name": "Alice", "score": 95, ...})
Returns the number 95
```

This exists so `sort_scores()` can pass it to `sorted()` as the `key=` argument without needing a lambda.

---

#### `sort_scores(scores)`
**Goal:** Return a new list sorted from highest score to lowest.

```
Uses Python's built-in sorted()
  key = get_score  → tells sorted() to look at the "score" field
  reverse = True   → highest first
Returns the sorted list (original list is NOT changed)
```

---

#### `show_leaderboard(scores)`
**Goal:** Print the top 3 scores neatly to the terminal.

```
Step 1: Call sort_scores(scores) → sorted_scores
Step 2: Take only the first 3 → sorted_scores[:3]
Step 3: Loop through them and print:
        Name | (Topic) | Score
```

---

### How to explain `leaderboard.py` to your instructor

> *"leaderboard.py handles all score persistence. `load_scores` reads the JSON file safely, `add_score` builds a dictionary for one result and appends it to the saved list before writing it back, `sort_scores` uses a helper function called `get_score` as the sort key so we avoid lambda, and `show_leaderboard` calls `sort_scores` first to guarantee order and then prints the top 3 entries."*

---
---

## Part 3: `game.py` — Step-by-Step Instructions for Each Function

> [!IMPORTANT] These are instructions and hints only. You write the actual code yourself.

---

### Already done: `clean(text)`
Converts text to lowercase and removes all spaces. Used to compare typed answers without worrying about case or accidental spaces. **No work needed here.**

---

### `check_mcq(question, choice)`

**What it must do:** The player types `1`, `2`, `3`, or `4`. Return `True` if that choice is correct.

**The key detail:** `question["answer"]` is a **0-based index** (0, 1, 2, or 3). But the player types **1-based** (1, 2, 3, or 4). So you need to subtract 1 from `choice` before comparing.

**Step-by-step logic:**
1. The function receives `question` (a dict) and `choice` (the number the player typed, as a string or int).
2. Convert `choice` to an integer using `int()`.
3. Subtract `1` from it (to convert from 1-based to 0-based).
4. Compare it to `question["answer"]`.
5. Return `True` if they match, `False` otherwise.

**Example:** Player types `3`. `int("3") - 1 = 2`. `question["answer"]` is `2`. ✅ Correct!

---

### `check_typed(question, player_answer)`

**What it must do:** The player types a text answer. Return `True` if it matches any item in `question["answers"]`.

**The key detail:** Use the `clean()` function already written at the top of the file — apply it to both the player's answer AND each item in `question["answers"]` before comparing. This way `"print(7//2)"` and `"print( 7 // 2 )"` both count as correct.

**Step-by-step logic:**
1. Call `clean(player_answer)` and store it.
2. Look at `question["answers"]`. It can be:
   - A **list** (for debug mode) — loop through each item, `clean()` it, and check if it matches.
   - A **string** (for output mode) — just `clean()` it and check directly.
3. Return `True` if any match is found, `False` otherwise.

> [!TIP] Use `isinstance(question["answers"], list)` to check if it's a list or a string.

---

### `calculate_score(seconds_taken, streak)`

**What it must do:** Calculate points earned for one correct answer based on speed and streak.

**Step-by-step logic:** You decide the formula, but here is a simple one that makes sense:
1. Start with a **base score** (e.g., `100` points for a correct answer).
2. **Speed bonus:** The faster the answer, the more bonus points. For example:
   - `speed_bonus = max(0, 30 - seconds_taken)` — gives up to 30 bonus points, 0 if took more than 30 seconds.
3. **Streak bonus:** Reward consecutive correct answers. For example:
   - `streak_bonus = streak * 10` — 10 extra points for each answer in the streak.
4. Return `base + speed_bonus + streak_bonus`.

> [!NOTE] `max(0, ...)` makes sure the speed bonus never goes negative if someone is really slow.

---

### `show_question(question)`

**What it must do:** Print the question text, then its code (if any), then its options (if MCQ).

**Step-by-step logic:**
1. Print `question["question"]`.
2. Check if `"code"` key exists in `question` — if yes, loop through `question["code"]` and print each line.
3. Check if `"options"` key exists — if yes, loop through `question["options"]` and print each one **numbered from 1** (since players type 1-4, not 0-3).

> [!TIP] Use `if "code" in question:` to safely check for an optional key.

---

### `run_set(questions, index, score, streak)`

**What it must do:** Ask one question at a time using **recursion** (a function that calls itself). Stop when all questions are done and return the final score.

**Step-by-step logic:**
1. **Base case (stop condition):** If `index` equals `len(questions)`, there are no more questions. Return `score`.
2. Get the current question: `question = questions[index]`.
3. Call `show_question(question)` to display it.
4. Record the time **before** the player answers using `import time` → `start = time.time()`.
5. Ask the player for their answer using `input()`.
6. Record the time **after** → `end = time.time()`. Calculate `seconds_taken = end - start`.
7. Check if the answer is correct:
   - If `"options"` is in `question` → use `check_mcq()`.
   - Otherwise → use `check_typed()`.
8. If correct:
   - `streak += 1`
   - `score += calculate_score(seconds_taken, streak)`
   - Print a "Correct!" message.
9. If wrong:
   - `streak = 0`
   - Print a "Wrong!" message and show the correct answer.
10. **Recursive call:** Call `run_set(questions, index + 1, score, streak)` and return whatever it returns.

> [!IMPORTANT] `run_set` must `return` the recursive call — `return run_set(...)` — otherwise the final score gets lost on the way back up.

---

### `choose_test_type()`

**What it must do:** Show the player the available test types and return whichever one they pick.

**Step-by-step logic:**
1. The test types are the **keys** of the `LEVELS` dictionary: `"multiple-choice-questions"`, `"debug"`, `"output"`.
2. Print them numbered (1, 2, 3).
3. Ask the player to type a number using `input()`.
4. Convert to `int`, subtract 1 to get the index, use it to look up the key.
5. Return the chosen test type string (e.g., `"debug"`).

> [!TIP] You can get a list of keys with `list(LEVELS.keys())`, then index into it.

---

### `choose_topic(test_type)`

**What it must do:** Show the topics for the chosen test type and return whichever one the player picks.

**Step-by-step logic:**
1. Access `LEVELS[test_type]["topics"]` — this is a dict whose keys are the topic names.
2. Print the topic names numbered (1, 2, 3).
3. Ask the player to pick one with `input()`.
4. Return the chosen topic string (e.g., `"loops"`).

---

### `pick_meme(last_meme)`

**What it must do:** Return a random meme key from `MEMES`, but try to avoid repeating the last one shown.

**Step-by-step logic:**
1. `import random` at the top of the file.
2. Get all meme keys: `keys = list(MEMES.keys())`.
3. If there is more than one meme key, remove `last_meme` from the list so it cannot be picked again.
4. Use `random.choice(keys)` to pick one randomly.
5. Return it.

---

### `main()`

**What it must do:** Tie everything together. This is the function that runs the whole game.

**Step-by-step logic:**
1. Ask the player for their name using `input()`.
2. Call `choose_test_type()` → store the result.
3. Call `choose_topic(test_type)` → store the result.
4. Get the questions list: `questions = LEVELS[test_type]["topics"][topic]`.
5. Call `run_set(questions, 0, 0, 0)` → store the returned final score.
6. Call `leaderboard.add_score(name, test_type, topic, final_score)` to save the score.
7. Call `leaderboard.show_leaderboard(leaderboard.load_scores())` to print the leaderboard.
8. *(Optional)* Call `pick_meme(None)` and show a fun meme at the end.

