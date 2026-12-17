from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow

class InitStyle:

    def apply(self, window: QMainWindow) -> None:
        colorSliderUnfilled = "#292929"
        colorSliderFilled = "#1a8187"
        colorMainBackground = "#000000"
        colorButtonBackground = "#121212"
        colorClickedButton = "#1a8187"
        colorText = "#a4d7da"

        window.setStyleSheet(f"""
        QWidget {{
            background-color: {colorMainBackground};
        }}
        QLabel {{
            font-size: 32px;
            color: {colorText};
        }}
        QSlider:horizontal {{
            border-radius: 10px;
            min-height: 100px;
            min-width: 25px;
        }}
        QSlider::groove:horizontal {{
            border-radius: 10px;
        }}
        QSlider::sub-page:horizontal {{
            background-color: {colorSliderFilled};
            border-radius: 10px;
            border-top-left-radius: 10px;
            border-bottom-left-radius: 10px;
        }}
        QSlider::add-page:horizontal {{
            background-color: {colorSliderUnfilled};
            border-radius: 0px;
            border-top-right-radius: 10px;
            border-bottom-right-radius: 10px;
        }}
        QSlider::handle:horizontal {{
            background: {colorSliderFilled};
            height: 100px;
            width: 56px;
            border-radius: 10px;
        }}
        QPushButton {{
            icon-size: 200px;
            max-height: 200px;
            max-width: 200px;
            border-color: black;
            border-radius: 50px;
            background-color: {colorButtonBackground};
        }}
        QPushButton:checked {{
            background-color: {colorSliderUnfilled};
        }}
        
        QPushButton:pressed {{
            background-color: {colorSliderUnfilled};
        }}
        """)