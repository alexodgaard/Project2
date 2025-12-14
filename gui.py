"""
gui.py
Defines the PyQt6 GUI for ClassroomGrader.
"""
from typing import List, Tuple
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QTextEdit,
    QMessageBox,
    QDialog,
    QListWidget,
)
from PyQt6.QtCore import Qt

from logic import calc_grades, validate_num_students, parse_scores_from_text
from storage import append_leaderboard_entry, read_leaderboard
from utils import generate_anonymous_id
from models import LeaderboardEntry


class MainWindow(QWidget):
    """Main application window."""

    def __init__(self) -> None:
        """Initialize the main window and layout."""
        super().__init__()
        self.setWindowTitle("ClassroomGrader")
        self.setFixedSize(560, 440)
        self._init_ui()

    def _init_ui(self) -> None:
        """Create widgets and layout."""
        layout = QVBoxLayout()
        form = QFormLayout()

        self.num_students_input = QLineEdit()
        self.num_students_input.setPlaceholderText("e.g. 5")
        form.addRow(QLabel("Total number of students:"), self.num_students_input)

        self.scores_input = QLineEdit()
        self.scores_input.setPlaceholderText("Enter space-separated scores (e.g. 88 92 75 ...)")
        form.addRow(QLabel("Scores (space-separated):"), self.scores_input)

        layout.addLayout(form)

        self.compute_button = QPushButton("Compute Grades")
        self.compute_button.clicked.connect(self.on_compute)
        layout.addWidget(self.compute_button)

        self.results_area = QTextEdit()
        self.results_area.setReadOnly(True)
        layout.addWidget(self.results_area)

        buttons_layout = QVBoxLayout()
        self.view_leaderboard_button = QPushButton("View Leaderboard")
        self.view_leaderboard_button.clicked.connect(self.on_view_leaderboard)
        buttons_layout.addWidget(self.view_leaderboard_button)

        layout.addLayout(buttons_layout)
        self.setLayout(layout)

    def on_compute(self) -> None:
        """Compute grades from user input, display results, and add average to leaderboard."""
        try:
            num_students_text = self.num_students_input.text().strip()
            num_students = validate_num_students(num_students_text)

            scores_text = self.scores_input.text().strip()
            scores = parse_scores_from_text(scores_text, num_students)

            best, grades = calc_grades(scores)

            lines = []
            for i, (s, g) in enumerate(zip(scores, grades), start=1):
                lines.append(f"Student {i} score is {s} and grade is {g}")
            avg = sum(scores) / len(scores)
            avg_grade = grade_for_value(avg, best)
            lines.append(f"\nThe average score is {avg:.2f}, a grade of {avg_grade}")

            # Display results
            self.results_area.setPlainText("\n".join(lines))

            # Append to leaderboard (anonymous)
            anon_id = generate_anonymous_id()
            entry = LeaderboardEntry(player_id=anon_id, score=round(avg, 2))
            append_leaderboard_entry(entry)

            QMessageBox.information(self, "Saved", "Class average saved anonymously to leaderboard.")

        except ValueError as e:
            QMessageBox.warning(self, "Input error", str(e))
        except Exception as e:
            QMessageBox.critical(self, "Unexpected error", f"An unexpected error occurred:\n{e}")

    def on_view_leaderboard(self) -> None:
        """Open a dialog listing the leaderboard entries."""
        try:
            entries = read_leaderboard()
            dlg = LeaderboardDialog(entries, parent=self)
            dlg.exec()
        except Exception as e:
            QMessageBox.critical(self, "Error reading leaderboard", str(e))


def grade_for_value(value: float, best: int) -> str:
    """
    Convert a numeric value to a letter grade using same logic as calc_grades.
    Used when displaying average.
    """
    # Recreate the provided grade() logic inline to avoid importing cycles
    if value >= best - 10:
        return "A"
    elif value >= best - 20:
        return "B"
    elif value >= best - 30:
        return "C"
    elif value >= best - 40:
        return "D"
    else:
        return "F"


class LeaderboardDialog(QDialog):
    """A simple dialog showing leaderboard entries."""

    def __init__(self, entries: List[LeaderboardEntry], parent=None) -> None:
        """Initialize dialog with entries."""
        super().__init__(parent)
        self.setWindowTitle("Leaderboard (Top Scores)")
        self.setFixedSize(360, 420)
        layout = QVBoxLayout()
        self.list_widget = QListWidget()
        if not entries:
            self.list_widget.addItem("No leaderboard entries yet.")
        else:
            # sort descending by score
            sorted_entries = sorted(entries, key=lambda e: e.score, reverse=True)
            for e in sorted_entries[:50]:  # limit to recent top 50
                self.list_widget.addItem(f"{e.player_id} — {e.score}")
        layout.addWidget(self.list_widget)
        self.setLayout(layout)
