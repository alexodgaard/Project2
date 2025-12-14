"""
logic.py
Contains grading logic and input parsing/validation.
"""
from typing import List, Tuple


def grade(score: int, best: int) -> str:
    """
    Determine a letter grade for a single score.

    :param score: The student's numeric score.
    :param best: The best score in the class.
    :return: Letter grade as string.
    """
    if score >= best - 10:
        return "A"
    elif score >= best - 20:
        return "B"
    elif score >= best - 30:
        return "C"
    elif score >= best - 40:
        return "D"
    else:
        return "F"


def calc_grades(scores: List[int]) -> Tuple[int, List[str]]:
    """
    Calculate best score and letter grades for a list of scores.

    :param scores: List of student scores (integers).
    :return: Tuple of (best_score, list_of_grades)
    """
    if not scores:
        raise ValueError("No scores provided.")
    best = max(scores)
    grades = []
    for i in scores:
        grades.append(grade(i, best))
    return best, grades


def validate_num_students(text: str) -> int:
    """
    Validate and parse the number of students input.

    :param text: Raw text from input box.
    :return: Parsed integer number of students.
    :raises ValueError: If invalid.
    """
    if not text:
        raise ValueError("Please enter the total number of students.")
    try:
        num = int(text)
    except ValueError:
        raise ValueError("Total number of students must be an integer.")
    if num <= 0:
        raise ValueError("Total number of students must be positive.")
    return num


def parse_scores_from_text(text: str, expected_count: int) -> List[int]:
    """
    Parse space-separated scores ensuring numeric and the expected count.

    :param text: Space-separated scores string.
    :param expected_count: How many scores we expect.
    :return: List of integer scores.
    :raises ValueError: On invalid format or count.
    """
    if not text:
        raise ValueError("Please enter student scores.")
    parts = text.split()
    if len(parts) < expected_count:
        raise ValueError(f"Expected {expected_count} scores but got {len(parts)}.")
    # Accept extra entries but only use first expected_count
    used = parts[:expected_count]
    scores = []
    for s in used:
        try:
            val = int(s)
        except ValueError:
            raise ValueError(f"Invalid score value: '{s}'. Scores must be integers.")
        if val < 0 or val > 100:
            raise ValueError(f"Score {val} out of valid range 0-100.")
        scores.append(val)
    return scores
