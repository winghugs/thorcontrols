from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel
import sys
import subprocess


class BrightnessControls(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout()

        layout.setContentsMargins(0, 0, 0, 0)

        self.updateTimer = QTimer(self)
        self.updateTimer.setInterval(1)
        self.updateTimer.timeout.connect(self.updateMonitor)
        self.updateTimer.start()


        self.allBrightTimer = QTimer(self)
        self.allBrightTimer.setInterval(50)
        self.allBrightTimer.setSingleShot(True)
        self.allBrightTimer.timeout.connect(self.allBrightTimerTriggered)

        self.topBrightTimer = QTimer(self)
        self.topBrightTimer.setInterval(50)
        self.topBrightTimer.setSingleShot(True)
        self.topBrightTimer.timeout.connect(self.topBrightTimerTriggered)

        self.botBrightTimer = QTimer(self)
        self.botBrightTimer.setInterval(50)
        self.botBrightTimer.setSingleShot(True)
        self.botBrightTimer.timeout.connect(self.botBrightTimerTriggered)

        # brightness section, top left
        self.brightTopLabel = QLabel("Top Screen")
        self.sliderBrightTop = QSlider(Qt.Orientation.Horizontal)
        self.sliderBrightTop.setMinimum(1)
        self.sliderBrightTop.setMaximum(100)
        self.sliderBrightTop.valueChanged.connect(self.brightnessTopChanged)

        self.brightBotLabel = QLabel("Bottom Screen")
        self.sliderBrightBottom = QSlider(Qt.Orientation.Horizontal)
        self.sliderBrightBottom.setMinimum(1)
        self.sliderBrightBottom.setMaximum(100)
        self.sliderBrightBottom.valueChanged.connect(self.brightnessBotChanged)


        self.brightAllLabel = QLabel("Both Screens")
        self.sliderBrightAll = QSlider(Qt.Orientation.Horizontal)
        self.sliderBrightAll.setMinimum(1)
        self.sliderBrightAll.setMaximum(100)
        self.sliderBrightAll.setValue(10)
        self.sliderBrightAll.valueChanged.connect(self.brightnessAllChanged)


        pairs = [
            (self.brightAllLabel, self.sliderBrightAll),
            (self.brightTopLabel, self.sliderBrightTop),
            (self.brightBotLabel, self.sliderBrightBottom),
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

    def writeBrightness(self, path, value):
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"{value}\n")

    def brightnessAllChanged(self):
        if self.allBrightTimer.isActive() == False:
            self.allBrightTimer.start()
        if self.allBrightTimer.remainingTime() > 0:
            self.allBrightTimer.stop()
            self.allBrightTimer.start()

    def brightnessTopChanged(self):
        if self.topBrightTimer.isActive() == False:
            self.topBrightTimer.start()
        if self.topBrightTimer.remainingTime() > 0:
            self.topBrightTimer.start()

    def brightnessBotChanged(self):
        if self.botBrightTimer.isActive() == False:
            self.botBrightTimer.start()
        if self.botBrightTimer.remainingTime() > 0:
            self.botBrightTimer.start()

    def allBrightTimerTriggered(self):
            self.updateTimer.stop()
            value = self.sliderBrightAll.value()
            topValue = round(value * .01 * 3412)
            botValue = round(value * .01 * 254)
            self.writeBrightness("/sys/class/backlight/ae96000.dsi.0/brightness", topValue)
            self.writeBrightness("/sys/class/backlight/ae94000.dsi.0/brightness", botValue)
            self.updateTimer.setInterval(1)
            self.updateTimer.start()

    def topBrightTimerTriggered(self):
            self.updateTimer.stop()
            value = round(self.sliderBrightTop.value() * .01 * 3412)
            self.writeBrightness("/sys/class/backlight/ae96000.dsi.0/brightness", value)
            self.updateTimer.start()

    def botBrightTimerTriggered(self):
            self.updateTimer.stop()
            value = round(self.sliderBrightBottom.value() * .01 * 254)
            self.writeBrightness("/sys/class/backlight/ae94000.dsi.0/brightness", value)
            self.updateTimer.start()

    # value monitoring
    def updateMonitor(self):
        if self.updateTimer.interval() == 1:
            self.updateTimer.setInterval(5000)
        topValue = round(self.readFile("/sys/class/backlight/ae96000.dsi.0/brightness") * 100 / 3412)
        botValue = round(self.readFile("/sys/class/backlight/ae94000.dsi.0/brightness") * 100 / 254)

        self.sliderBrightBottom.blockSignals(True)
        self.sliderBrightBottom.setValue(botValue)
        self.sliderBrightBottom.blockSignals(False)

        self.sliderBrightTop.blockSignals(True)
        self.sliderBrightTop.setValue(topValue)
        self.sliderBrightTop.blockSignals(False)