#!/bin/bash
# Builds "Nine Moons.app" into ./dist. Run: bash app/build_mac_app.sh
set -e
cd "$(dirname "$0")"
python3 -m venv .venv
source .venv/bin/activate
pip install --quiet --upgrade pip pywebview pyinstaller
pyinstaller --windowed --noconfirm --name "Nine Moons" --add-data "../index.html:." nine_moons.py
echo "Done. Your app is at: $(pwd)/dist/Nine Moons.app"
open dist
