import sys
import subprocess
import os
os.environ["QT_QPA_PLATFORM"] = "xcb"
os.environ["QT_ENABLE_HIGHDPI_SCALING"]= "0"
from PySide6.QtCore import QSize, Qt, QTimer, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel, QStackedLayout
from PySide6.QtDBus import QDBusAbstractAdaptor
from widgets.main_controls import MainControlTab
from widgets.blackout import BlackoutButton
from backend.dbus_handler import WindowDBus

from style import InitStyle

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ThorControls")
        self.setFixedSize(QSize(1240,1080))
        self.setWindowFlag(Qt.WindowType.FramelessWindowHint, True)
        self.controlTab = MainControlTab(self)
        self.blackoutTab = BlackoutButton(self)
        self.controlTab.blackoutRequested.connect(self.blackoutReq)
        self.blackoutTab.blackoutCancelled.connect(self.blackoutCancel)
        self.dbusAdaptor = WindowDBus(self)
        self.layout = QStackedLayout()
        self.layout.addWidget(self.controlTab)
        self.layout.addWidget(self.blackoutTab)
        self.layout.setCurrentIndex(0)

        central_widget = QWidget()
        central_widget.setLayout(self.layout)
        self.setCentralWidget(central_widget)

    def blackoutReq(self):
        self.layout.setCurrentIndex(1)
    
    def blackoutCancel(self):
        self.layout.setCurrentIndex(0)

    def showEvent(self, event):
        super().showEvent(event)
        if hasattr(self, "dbusAdaptor"):
            self.dbusAdaptor.visibilityChange.emit(True)
            self.dbusAdaptor.windowShown.emit()

    def hideEvent(self, event):
        super().hideEvent(event)
        if hasattr(self, "dbusAdaptor"):
            self.dbusAdaptor.visibilityChange.emit(False)
            self.dbusAdaptor.windowHidden.emit()

app = QApplication(sys.argv)
app.setApplicationName("ThorControls")
window = MainWindow()
InitStyle().apply(window)
window.hide()
app.exec()

