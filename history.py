# Saving and loading every answer a player gives (attempts).
# Steps for every function are in SYNTAX_TERROR_FUNCTION_GUIDE.md.

ATTEMPTS_FILE = "attempts.json"


def load_attempts():
    """Return the list of saved attempts. [] if no usable file."""
    pass


def save_attempts(username, test_type, topic, attempts):
    """Add the username, test type and topic to each attempt,
    then add them all to the saved file."""
    pass


def get_user_attempts(username):
    """Return only this user's attempts, oldest first."""
    pass
