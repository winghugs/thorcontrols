import sys
from PySide6.QtCore import QObject, Signal, Slot, ClassInfo
from PySide6.QtDBus import QDBusAbstractAdaptor, QDBusConnection
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow, QVBoxLayout, QWidget

SERVICE_NAME="com.winghugs.ThorControls"
OBJECT_PATH="/com/winghugs/ThorControls/Window"
INTERFACE_NAME = "com.winghugs.ThorControls.Window"

@ClassInfo({"D-Bus Interface": "com.winghugs.ThorControls.Window"})
class WindowDBus(QDBusAbstractAdaptor):
    visibilityChange = Signal(bool)
    windowShown = Signal()
    windowHidden = Signal()

    def __init__(self, parent):
        super().__init__(parent)
        self.mainWindow = parent
        bus = QDBusConnection.sessionBus()
        bus.registerService(SERVICE_NAME)
        bus.registerObject(OBJECT_PATH, parent, QDBusConnection.RegisterOption.ExportAdaptors)

    @Slot()
    def showWindow(self):
        self.mainWindow.show()

    @Slot()
    def hideWindow(self):
        self.mainWindow.hide()
    
    @Slot()
    def toggleWindow(self):
        if self.mainWindow.isVisible():
            self.mainWindow.hide()
        else:
            self.mainWindow.show()



