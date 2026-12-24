#!/bin/bash
cd "$(dirname "$0")/Atlas" || exit 1
python3 scripts/atlas_dashboard.py
open ~/Desktop/atlas-dashboard.html
