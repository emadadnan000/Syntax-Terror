# Syntax Terror

Syntax Terror is a Python quiz game for practicing core programming concepts. It includes multiple-choice questions, code debugging challenges, output prediction questions, player accounts, score tracking, performance reports, and a hidden-meme reveal mechanic.

The project supports both a command-line interface and a browser-based Flask interface.

## **Play the game:** [https://emadadnan789.pythonanywhere.com](https://emadadnan789.pythonanywhere.com)

## Game modes

- **Line-Up**: multiple-choice questions
- **Case Files**: debug and fix code; correct answers reveal tiles in a hidden meme
- **Interrogation**: predict program output

Available topics in each mode:

- Data types
- Loops
- Nested loops and lists

## Features

- Randomized question order
- Hint penalties and streak-based scoring
- Guest and registered-player modes
- SHA-256 password storage
- Top-score leaderboards filtered by game mode and topic
- Attempt history and weakest-topic reports for registered users
- Browser interface served through Flask

## Requirements

- Python 3
- Flask

## Setup

Clone the repository and enter the project directory:

```bash
git clone https://github.com/emadadnan000/Syntax-Terror.git
cd Syntax-Terror
```

Install Flask:

```bash
pip install flask
```

## Run the web app

```bash
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

## Run the command-line app

```bash
python game.py
```

Follow the prompts to register, log in as a guest, choose a game mode and topic, and play.

## Data storage

The application stores local JSON data in the project directory:

- `users.json`: registered usernames and hashed passwords
- `score.json`: leaderboard entries
- `attempts.json`: saved attempts for registered users

These files are ignored by Git and are created or updated as players use the application.

## Project structure

- `app.py`: Flask API and web server
- `index.html`: browser interface
- `game.py`: CLI game flow and scoring logic
- `cases.py`: quiz questions and hidden memes
- `accounts.py`: registration and login
- `leaderboard.py`: score loading, sorting, and saving
- `history.py`: player attempt history
- `report.py`: performance reports and mistake summaries
- `memes/`: images used by the Case Files mode

## Testing

Several modules include built-in manual test blocks. Run them directly:

```bash
python game.py --test
python accounts.py
python leaderboard.py
python report.py
python history.py
```
