from PySide6.QtCore import QSize, Qt, QTimer, Signal
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel
import sys
import subprocess
import qtawesome as qta
import dbus



class DeviceControls(QWidget):
    blackoutRequested = Signal(int)

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QGridLayout()

        layout.setContentsMargins(0, 0, 0, 0)

        # icon stuff


        iconNames = {
            "btIcon": ("mdi6.bluetooth", "mdi6.bluetooth-off"),
            "kbIcon": ("mdi6.keyboard", "mdi6.keyboard-off"),
            "msIcon": ("mdi6.mouse", "mdi6.mouse-off"),
            "clIcon": ("mdi6.close", "mdi6.close"),
            "wfIcon": ("mdi6.wifi", "mdi6.wifi-off"),
            "pwIcon": ("mdi6.power", "mdi6.power"),

        }
        icons = {}
        for name, (iconOn, iconOff) in iconNames.items():
            icons[name] = qta.icon(
                    iconOn,
                    color_off="#292929",
                    color_off_active="#292929",
                    icon_off=iconOff,
                    icon_off_active=iconOff,
                    color_on="#1a8187",
                    color_on_active="#1a8187",
                    icon_on=iconOn,
                    icon_on_active=iconOn,
                )
            


        self.updateTimer = QTimer(self)
        self.updateTimer.setInterval(1)
        self.updateTimer.timeout.connect(self.updateMonitor)
        self.updateTimer.start()

        # device controls, bottom left
        self.keyboardToggle = QPushButton(icons["kbIcon"], "")
        self.keyboardToggle.setCheckable(True)
        self.keyboardToggle.clicked.connect(self.keyboardToggleClicked)

        self.mouseModeButton = QPushButton(icons["msIcon"], "")
        self.mouseModeButton.setCheckable(True)
        self.mouseModeButton.clicked.connect(self.mouseModeClicked)

        self.blankScreenButton = QPushButton(icons["clIcon"], "")
        self.blankScreenButton.clicked.connect(self.blankScreenClicked)

        self.wifiButton = QPushButton(icons["wfIcon"], "")
        self.wifiButton.setCheckable(True)
        self.wifiButton.clicked.connect(self.wifiClicked)

        self.bluetoothButton = QPushButton(icons["btIcon"], "")
        self.bluetoothButton.setCheckable(True)
        self.bluetoothButton.clicked.connect(self.bluetoothClicked)

        self.powerButton = QPushButton(icons["pwIcon"], "")
        self.powerButton.clicked.connect(self.powerButtonClicked)

        layout.addWidget(self.bluetoothButton, 2, 0)
        layout.addWidget(self.keyboardToggle, 0, 0)
        layout.addWidget(self.mouseModeButton, 0, 1)
        layout.addWidget(self.blankScreenButton, 0, 2)
        layout.addWidget(self.wifiButton, 2, 1)
        layout.addWidget(self.powerButton, 2, 2)

        self.updateMonitor

        self.setLayout(layout)
    
    def bluetoothClicked(self):
        if self.wifiCheck():
            subprocess.run(["nmcli", "radio", "wifi", "off"], text=True, timeout=2, check=False)
        if not self.wifiCheck():
            subprocess.run(["nmcli", "radio", "wifi", "on"], text=True, timeout=2, check=False)

    def keyboardToggleClicked(self):
        if self.virtKeyboardCheck():
            self.virtKeyboardSwitch(0)
        elif not self.virtKeyboardCheck():
            self.virtKeyboardSwitch(2)

    def blankScreenClicked(self):
        self.blackoutRequested.emit(1)

    def wifiClicked(self):
        if self.wifiCheck():
            subprocess.run(["nmcli", "radio", "wifi", "off"], text=True, timeout=2, check=False)
        elif not self.wifiCheck():
            subprocess.run(["nmcli", "radio", "wifi", "on"], text=True, timeout=2, check=False)

    def powerButtonClicked(self):
        bus = dbus.SessionBus()
        logoutPrompt = bus.get_object("org.kde.LogoutPrompt", "/LogoutPrompt")
        iface = dbus.Interface(logoutPrompt, dbus_interface="org.kde.LogoutPrompt")
        iface.promptAll()

    def mouseModeClicked(self):
        print("mouse mode clicked")

    def readFile(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return int(f.read().strip())

    def virtKeyboardSwitch(self, value):
        bus = dbus.SessionBus()
        kwinEffects = bus.get_object("org.kde.KWin", "/VirtualKeyboard")
        properties = dbus.Interface(kwinEffects, dbus.PROPERTIES_IFACE)
        keyboardActive = properties.Set("org.kde.kwin.VirtualKeyboard", "mode", dbus.UInt32(value))

    def virtKeyboardCheck(self) -> bool:
        bus = dbus.SessionBus()
        kwinEffects = bus.get_object("org.kde.KWin", "/VirtualKeyboard")
        properties = dbus.Interface(kwinEffects, dbus.PROPERTIES_IFACE)
        keyboardActive = properties.Get("org.kde.kwin.VirtualKeyboard", "mode")
        if keyboardActive == 2:
            return True
        else:
            return False


    def bluetoothCheck(self) -> bool:
        result = subprocess.run(["bluetoothctl", "show"], capture_output=True, text=True, timeout=2, check=False)
        if "Powered: yes" in result.stdout:
            return True
        else:
            return False

    def wifiCheck(self) -> bool:
        result = subprocess.run(["nmcli", "radio", "wifi"], capture_output=True, text=True, timeout=2, check=False)
        if "enabled" in result.stdout:
            return True
        else:
            return False

    # value monitoring
    def updateMonitor(self):
        self.updateTimer.setInterval(5000)
        self.bluetoothButton.setChecked(self.bluetoothCheck())
        self.wifiButton.setChecked(self.wifiCheck())
        self.keyboardToggle.setChecked(self.virtKeyboardCheck())