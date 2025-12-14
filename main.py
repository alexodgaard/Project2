"""
main.py
Entry point for the ClassroomGrader PyQt6 application.
"""
from PyQt6.QtWidgets import QApplication
import sys

from gui import MainWindow


def main() -> None:
    """Start the Qt application and show the main window."""
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
