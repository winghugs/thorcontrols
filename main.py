import sys
import subprocess
import os
os.environ["QT_QPA_PLATFORM"] = "xcb"
os.environ["QT_ENABLE_HIGHDPI_SCALING"]= "0"
from PySide6.QtCore import QSize, Qt, QTimer, Signal
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel, QStackedLayout
from widgets.main_controls import MainControlTab
from widgets.blackout import BlackoutButton
from style import InitStyle


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ThorOverlay")
        self.setFixedSize(QSize(1240,1080))
        self.controlTab = MainControlTab(self)
        self.blackoutTab = BlackoutButton(self)
        self.controlTab.blackoutRequested.connect(self.blackoutReq)
        self.blackoutTab.blackoutCancelled.connect(self.blackoutCancel)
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

        
        
        


app = QApplication(sys.argv)
window = MainWindow()
InitStyle().apply(window)
window.show()
app.exec()



#SUBSYSTEM=="backlight", KERNEL=="ae94000.dsi.0", RUN+="/bin/chgrp video /sys/class/backlight/%k/brightness", RUN+="/bin/chmod g+w /sys/class/backlight/%k/brightness"
#SUBSYSTEM=="backlight", KERNEL=="ae96000.dsi.0", RUN+="/bin/chgrp video /sys/class/backlight/%k/brightness", RUN+="/bin/chmod g+w /sys/class/backlight/%k/brightness"
