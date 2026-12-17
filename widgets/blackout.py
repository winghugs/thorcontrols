from PySide6.QtCore import QSize, Qt, QTimer, Signal
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel

class BlackoutButton(QWidget):
    blackoutCancelled = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        blackoutButton = QPushButton()
        blackoutButton.clicked.connect(self.blackoutButtonClicked)
        blackoutButton.setStyleSheet("""
            QPushButton {
                max-height: 1080px;
                max-width: 1240px;
                background-color: black;
            }
        """)
        layout.addWidget(blackoutButton)
        self.setLayout(layout)

    def blackoutButtonClicked(self):
        print("clicked!")
        self.blackoutCancelled.emit(0)