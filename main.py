from PySide6.QtCore import QSize, Qt, QTimer
from PySide6.QtWidgets import  QApplication, QWidget, QMainWindow, QPushButton, QSlider, QVBoxLayout, QGridLayout, QHBoxLayout, QLabel
import sys
import subprocess



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ThorOverlay")
        self.setFixedSize(QSize(1240,1080))
        layout = QGridLayout()
        layout.setContentsMargins(50,0,50,0)
        layout.setHorizontalSpacing(50)
        layout.setRowMinimumHeight(0, 300)
        layout.setColumnMinimumWidth(0, 600)
        layout.setRowMinimumHeight(1, 300)
        layout.setColumnMinimumWidth(1, 600)
        layout_bright = QVBoxLayout()
        layout_windows = QGridLayout()
        layout_volume = QVBoxLayout()
        layout_device = QGridLayout()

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
        self.sliderBrightTop.setMaximum(3413)
        self.sliderBrightTop.valueChanged.connect(self.brightnessTopChanged)

        self.brightBotLabel = QLabel("Bottom Screen")
        self.sliderBrightBottom = QSlider(Qt.Orientation.Horizontal)
        self.sliderBrightBottom.setMinimum(1)
        self.sliderBrightBottom.setMaximum(255)
        self.sliderBrightBottom.valueChanged.connect(self.brightnessBotChanged)


        self.brightAllLabel = QLabel("Both Screens")
        self.sliderBrightAll = QSlider(Qt.Orientation.Horizontal)
        self.sliderBrightAll.setMinimum(1)
        self.sliderBrightAll.setMaximum(100)
        self.sliderBrightAll.valueChanged.connect(self.brightnessAllChanged)

        layout_bright.addWidget(self.brightAllLabel)
        layout_bright.addWidget(self.sliderBrightAll)
        layout_bright.addWidget(self.brightTopLabel)
        layout_bright.addWidget(self.sliderBrightTop)
        layout_bright.addWidget(self.brightBotLabel)
        layout_bright.addWidget(self.sliderBrightBottom)

        # window controls, top right
        self.closeWindow = QPushButton("Close")
        self.closeWindow.clicked.connect(self.closeWindowClicked)

        self.minimizeWindow = QPushButton("Minimize")
        self.minimizeWindow.clicked.connect(self.minimizeClicked)

        self.swapWindow = QPushButton("Swap")
        self.swapWindow.clicked.connect(self.swapClicked)

        self.presentWindows = QPushButton("Present")
        self.presentWindows.clicked.connect(self.presentClicked)

        layout_windows.addWidget(self.closeWindow, 0, 0)
        layout_windows.addWidget(self.minimizeWindow, 0, 1)
        layout_windows.addWidget(self.swapWindow, 1, 0)
        layout_windows.addWidget(self.presentWindows, 1, 1)

        # device controls, bottom left
        self.keyboardToggle = QPushButton("Keyboard")
        self.keyboardToggle.setCheckable(True)
        self.keyboardToggle.clicked.connect(self.keyboardToggleClicked)

      #  self.quickmenuButton = QPushButton("Quick")
      #  self.quickmenuButton.clicked.connect(self.quickmenuClicked)

        self.mouseModeButton = QPushButton("Mouse")
        self.mouseModeButton.setCheckable(True)
        self.mouseModeButton.clicked.connect(self.mouseModeClicked)

        self.closeOverlayButton = QPushButton("Close Overlay")
        self.closeOverlayButton.clicked.connect(self.closeOverlayClicked)

        self.wifiButton = QPushButton("WiFi")
        self.wifiButton.setCheckable(True)
        self.wifiButton.clicked.connect(self.wifiClicked)

        self.bluetoothButton = QPushButton("Bluetooth")
        self.bluetoothButton.setCheckable(True)
        self.bluetoothButton.clicked.connect(self.bluetoothClicked)

        self.powerButton = QPushButton("Power")
        self.powerButton.clicked.connect(self.powerButtonClicked)

        layout_device.addWidget(self.bluetoothButton, 2, 0)
        layout_device.addWidget(self.keyboardToggle, 0, 0)
        #layout_device.addWidget(self.quickmenuButton, 0, 1)
        layout_device.addWidget(self.mouseModeButton, 0, 1)
        layout_device.addWidget(self.closeOverlayButton, 0, 2)
        layout_device.addWidget(self.wifiButton, 2, 1)
        layout_device.addWidget(self.powerButton, 2, 2)

        # volume controls, bottom right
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

        layout_volume.addWidget(self.volumeMainLabel)
        layout_volume.addWidget(self.volumeSliderMain)
        layout_volume.addWidget(self.volumeTopLabel)
        layout_volume.addWidget(self.volumeSliderTop)
        layout_volume.addWidget(self.volumeBotLabel)
        layout_volume.addWidget(self.volumeSliderBottom)

        layout.addLayout(layout_bright, 0, 0)
        layout.addLayout(layout_device, 1, 0)
        layout.addLayout(layout_windows, 0, 1)
        layout.addLayout(layout_volume, 1, 1)
       
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
        self.updateMonitor

    # brightness backend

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
            self.topBrightTimer.stop()
            self.topBrightTimer.start()

    def brightnessBotChanged(self):
        if self.botBrightTimer.isActive() == False:
            self.botBrightTimer.start()
        if self.botBrightTimer.remainingTime() > 0:
            self.botBrightTimer.stop()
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
            value = self.sliderBrightTop.value()
            self.writeBrightness("/sys/class/backlight/ae96000.dsi.0/brightness", value)
            self.updateTimer.start()

    def botBrightTimerTriggered(self):
            self.updateTimer.stop()
            value = self.sliderBrightBottom.value()
            self.writeBrightness("/sys/class/backlight/ae94000.dsi.0/brightness", value)
            self.updateTimer.start()


    def readFile(self, path):
        with open(path, "r", encoding="utf-8") as f:
            return int(f.read().strip())

    # device backend
    def bluetoothClicked(self):
        print("bt clicked")

    def keyboardToggleClicked(self):
        print("keyboard clicked")

 #   def quickmenuClicked(self):
  #      print("quick clicked")

    def closeOverlayClicked(self):
        print("close overlay clicked")

    def wifiClicked(self):
        print("wifi clicked")

    def powerButtonClicked(self):
        print("power clicked")

    def mouseModeClicked(self):
        print("mouse mode clicked")

    def bluetoothCheck(self) -> bool:
        result = subprocess.run(["bluetoothctl", "show"], capture_output=True, text=True, timeout=2, check=False)
        if "Powered: yes" in result.stdout:
            return True
        else:
            return False       

    # window backend
    def closeWindowClicked(self):
        print("close clicked")

    def minimizeClicked(self):
        print("minimize clicked")

    def swapClicked(self):
        print("swap clicked")

    def presentClicked(self):  
        print("present clicked")

    # volume backend
    


    # value monitoring
    def updateMonitor(self):
        if self.updateTimer.interval() == 1:
            self.updateTimer.setInterval(5000)
        topValue = self.readFile("/sys/class/backlight/ae96000.dsi.0/brightness")
        botValue = self.readFile("/sys/class/backlight/ae94000.dsi.0/brightness")
        bluetoothStatus = self.bluetoothCheck()
        
        self.sliderBrightBottom.blockSignals(True)
        self.sliderBrightBottom.setValue(botValue)
        self.sliderBrightBottom.blockSignals(False)

        self.sliderBrightTop.blockSignals(True)
        self.sliderBrightTop.setValue(topValue)
        self.sliderBrightTop.blockSignals(False)
        self.bluetoothButton.setChecked(bluetoothStatus)


app = QApplication(sys.argv)
window = MainWindow()
window.ensurePolished()
window.show()
app.exec()



#SUBSYSTEM=="backlight", KERNEL=="ae94000.dsi.0", RUN+="/bin/chgrp video /sys/class/backlight/%k/brightness", RUN+="/bin/chmod g+w /sys/class/backlight/%k/brightness"
#SUBSYSTEM=="backlight", KERNEL=="ae96000.dsi.0", RUN+="/bin/chgrp video /sys/class/backlight/%k/brightness", RUN+="/bin/chmod g+w /sys/class/backlight/%k/brightness"
