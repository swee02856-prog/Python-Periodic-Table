#!/usr/bin/env bash
set -euo pipefail

pyinstaller --noconfirm --clean --onefile --windowed --add-data "assets:assets" --collect-all periodictable --name PeriodicTable main.py
echo "Built dist/PeriodicTable"
