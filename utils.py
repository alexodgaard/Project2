"""
utils.py
Utility helpers.
"""
import random
import string


def generate_anonymous_id() -> str:
    """
    Generate a short anonymous id for leaderboard entries.

    :return: String like "Anon-3F2B".
    """
    token = "".join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"Anon-{token}"
