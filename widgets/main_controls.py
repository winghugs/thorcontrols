from PySide6.QtCore import Signal
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel
from widgets.window import WindowControls
from widgets.brightness import BrightnessControls
from widgets.volume import VolumeControls
from widgets.device import DeviceControls
from style import InitStyle

class MainControlTab(QWidget):
    blackoutRequested = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QGridLayout()
        layout.setContentsMargins(25, 25, 25, 25)
        layout.setHorizontalSpacing(50)
        self.brightnessControlWidget = BrightnessControls(self)
        self.windowControlWidget = WindowControls(
            parent,
            hideFunction=self.window().hide,
            showFunction=self.window().show
        )
        self.volumeControlWidget = VolumeControls(self)
        self.deviceControlWidget = DeviceControls(self)
        self.deviceControlWidget.blackoutRequested.connect(self.blackoutRequested.emit)

        layout.addWidget(self.brightnessControlWidget, 0, 0)
        layout.addWidget(self.deviceControlWidget, 1, 0)
        layout.addWidget(self.windowControlWidget, 0, 1)
        layout.addWidget(self.volumeControlWidget, 1, 1)
       
        self.setLayout(layout)

