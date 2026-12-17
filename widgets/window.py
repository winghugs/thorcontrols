from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import QWidget, QPushButton, QGridLayout
from pynput import mouse
import qtawesome as qta
import dbus
import time
from functools import partial


class WindowControls(QWidget):
    def __init__(self, parent=None, hideFunction=None, showFunction=None):
        super().__init__(parent)
        layout = QGridLayout()
        self.hideFunction = hideFunction or (
            parent.hide if parent is not None else lambda: None
        )
        self.showFunction = showFunction or (
            parent.show if parent is not None else lambda: None
        )

        layout.setContentsMargins(0, 0, 0, 0)
        layout.setHorizontalSpacing(10)
        layout.setVerticalSpacing(10)

        iconNames = {

            "miniIcon": ("fa6s.minimize"),
            "presentIcon": ("msc.multiple-windows"),
            "swapIcon": ("mdi6.swap-vertical-bold"),
        }
        icons = {}
        for name, (iconName) in iconNames.items():
            icons[name] = qta.icon(
                    iconName,
                    color="#12585c",
                )

        killIcon = qta.icon("mdi6.skull-crossbones", color="#630b0b")

        # window controls, top right
        self.closeWindow = QPushButton(killIcon, "")
        self.closeWindow.clicked.connect(self.closeWindowClicked)

        self.minimizeWindow = QPushButton(icons["miniIcon"], "")
        self.minimizeWindow.clicked.connect(self.minimizeClicked)

        self.swapWindow = QPushButton(icons["swapIcon"], "")
        self.swapWindow.clicked.connect(self.swapClicked)

        self.presentWindows = QPushButton(icons["presentIcon"], "")
        self.presentWindows.clicked.connect(self.presentClicked)

        layout.addWidget(self.closeWindow, 0, 0)
        layout.addWidget(self.minimizeWindow, 0, 1)
        layout.addWidget(self.swapWindow, 1, 0)
        layout.addWidget(self.presentWindows, 1, 1)
       

        self.setLayout(layout)

    # window backend
    def closeWindowClicked(self):
        self.windowSelector("Window Close")

    def minimizeClicked(self):
        self.windowSelector("Window Minimize")

    def swapClicked(self):
        self.windowSelector("Window to Next Screen")

    def presentClicked(self):  
        self.kdeInvoke("Overview")

    def windowSelector(self, command):
        self.hideFunction()
        self.kdeInvoke("Overview")
        self.commandTimer(command)
    
    def commandTimer(self, command):
        self.overviewTimerCount = 0
        self.overviewTimer = QTimer(self)
        self.overviewTimer.setInterval(500)
        self.overviewTimer.setSingleShot(True)
        self.overviewTimer.timeout.connect(partial(self.overviewTimerLoop, command))
        self.overviewTimer.start()

    def kdeInvoke(self, shortcut):
        bus = dbus.SessionBus()
        kglobalaccel = bus.get_object("org.kde.kglobalaccel", "/component/kwin")
        iface = dbus.Interface(kglobalaccel, dbus_interface="org.kde.kglobalaccel.Component")
        iface.invokeShortcut(shortcut)

    def isOverviewUp(self):
        bus = dbus.SessionBus()
        kwinEffects = bus.get_object("org.kde.KWin", "/Effects")
        properties = dbus.Interface(kwinEffects, dbus.PROPERTIES_IFACE)
        activeEffects = properties.Get("org.kde.kwin.Effects", "activeEffects")
        if "overview" in list(activeEffects):
            print("true")
            return True
        else:
            print("false")
            return False

    def overviewTimerLoop(self, command):
        self.overviewTimerCount += 1
        if self.overviewTimerCount > 12:
            self.overviewTimer.stop()
            self.kdeInvoke("Overview")
            self.showFunction()
            return "timeout"
        if self.isOverviewUp():
            self.overviewTimer.start()
        elif not self.isOverviewUp():
            self.kdeInvoke(str(command))
            self.showFunction()
