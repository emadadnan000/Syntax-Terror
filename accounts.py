# Registering and logging in players.
# Steps for every function are in SYNTAX_TERROR_FUNCTION_GUIDE.md.

USERS_FILE = "users.json"


def load_users():
    """Return a dictionary of username -> stored password.
    Return {} if the file is missing, empty or damaged."""
    pass


def save_users(users):
    """Write the whole users dictionary to USERS_FILE."""
    pass


def scramble_password(password):
    """Return the scrambled (hashed) text of a password."""
    pass


def register(username, password):
    """Create an account. Return (True or False, message)."""
    pass


def login(username, password):
    """Check a login. Return (True or False, message)."""
    pass


def login_menu():
    """Show Register / Login / Guest until one works.
    Return the username to use for this session."""
    pass
