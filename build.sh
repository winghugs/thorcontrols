#!/bin/sh

echo "Entering virtual environment"
source .venv/bin/activate

echo "Building..."
python -m nuitka --mode=onefile --enable-plugins=pyside6 main.py

mv ./main.bin $HOME/.local/bin/thorcontrols
