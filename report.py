# Building and printing a player's report.
# Steps for every function are in SYNTAX_TERROR_FUNCTION_GUIDE.md.

from cases import LEVELS
import history


def count_results(user_attempts):
    """Return {test_type: {topic: {"correct": n, "total": n}}}."""
    pass


def find_weakest(counts):
    """Return (test_type, topic, accuracy) of the weakest area,
    or None if no topic has enough answers."""
    pass


def list_mistakes(user_attempts):
    """Return the wrong attempts, newest first."""
    pass


def show_report(username):
    """Print totals, accuracy per topic, the weakest area and
    the latest mistakes."""
    pass


def build_retry_questions(user_attempts):
    """OPTIONAL: return the original question dictionaries the
    player got wrong, ready to pass to run_set."""
    pass
