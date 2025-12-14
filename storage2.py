"""
storage2.py
CSV-based leaderboard storage utilities.
"""
import csv
import os
from typing import List

from dataclass import LeaderboardEntry

LEADERBOARD_FILE = "leaderboard.csv"
CSV_HEADERS = ["player_id", "score"]


def append_leaderboard_entry(entry: LeaderboardEntry) -> None:
    """
    Append an anonymous leaderboard entry to the CSV file.

    :param entry: LeaderboardEntry instance to save.
    """
    try:
        file_exists = os.path.exists(LEADERBOARD_FILE)
        with open(LEADERBOARD_FILE, mode="a", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
            if not file_exists:
                writer.writeheader()
            writer.writerow({"player_id": entry.player_id, "score": entry.score})
    except IOError as e:
        raise IOError(f"Failed to write leaderboard file: {e}")


def read_leaderboard() -> List[LeaderboardEntry]:
    """
    Read all leaderboard entries from the CSV file.

    :return: List of LeaderboardEntry objects.
    """
    entries = []
    if not os.path.exists(LEADERBOARD_FILE):
        return entries
    try:
        with open(LEADERBOARD_FILE, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    score = float(row.get("score", 0))
                    pid = row.get("player_id", "Anon")
                    entries.append(LeaderboardEntry(player_id=pid, score=score))
                except ValueError:
                    # skip malformed rows but continue reading
                    continue
    except IOError as e:
        raise IOError(f"Couldn't read leaderboard file: {e}")
    return entries
