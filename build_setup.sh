#!/bin/bash
set -e

echo "Setting up venv..."

python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install nuitka pyside6 dbus-python qtawesome patchelf

echo "You can now run build.sh (or make edits)"


