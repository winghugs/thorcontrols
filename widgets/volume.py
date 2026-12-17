from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel
import sys
import subprocess



class VolumeControls(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)

        self.updateTimer = QTimer(self)
        self.updateTimer.setInterval(1)
        self.updateTimer.timeout.connect(self.updateMonitor)
        self.updateTimer.start()

        self.volumeMainLabel = QLabel("Master Volume")
        self.volumeSliderMain = QSlider(Qt.Orientation.Horizontal)
        self.volumeSliderMain.setMinimum(0)
        self.volumeSliderMain.setMaximum(100)

        self.volumeTopLabel = QLabel("Top Screen Volume")
        self.volumeSliderTop = QSlider(Qt.Orientation.Horizontal)
        self.volumeSliderTop.setMinimum(0)
        self.volumeSliderTop.setMaximum(100)

        self.volumeBotLabel = QLabel("Bottom Screen Volume")
        self.volumeSliderBottom = QSlider(Qt.Orientation.Horizontal)
        self.volumeSliderBottom.setMinimum(0)
        self.volumeSliderBottom.setMaximum(100)

        pairs = [
            (self.volumeMainLabel, self.volumeSliderMain),
            (self.volumeTopLabel, self.volumeSliderTop),
            (self.volumeBotLabel, self.volumeSliderBottom),
        ]

        for label, slider in pairs:
            pairLayout = QVBoxLayout()
            pairLayout.setContentsMargins(0,0,0,50)
            pairLayout.setSpacing(1)
            pairLayout.addWidget(label, alignment=Qt.AlignmentFlag.AlignHCenter)
            pairLayout.addWidget(slider)

            layout.addLayout(pairLayout)

        self.updateMonitor

        self.setLayout(layout)


    def readFile(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return int(f.read().strip())

    # value monitoring
    def updateMonitor(self):
        return ""