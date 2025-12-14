"""
dataclass.py
Data models used in the project.
"""
from dataclasses import dataclass


@dataclass
class LeaderboardEntry:
    """
    Dataclass representing a single leaderboard entry.

    :param player_id: Anonymous identifier for the player (e.g., "Anon-3F2B").
    :param score: Numeric score (float or int).
    """
    player_id: str
    score: float
