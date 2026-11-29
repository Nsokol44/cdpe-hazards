#!/usr/bin/env bash
# One-command rerun of the TAC revision Phase 1 + Phase 2 analyses.
# Requires the venv in .venv (python 3.12; numpy 2.5.5, pandas 3.1.1,
# statsmodels 0.15.0, scipy 1.18.1 - see requirements.txt).
# The SPC file is downloaded only if absent; the copy of record is
# data/1950-2025_actual_tornadoes.csv (MD5 70155da9280c9a73cc84819ee74c6caf).
set -euo pipefail
cd "$(dirname "$0")"
PY=.venv/bin/python
if [ ! -f data/1950-2025_actual_tornadoes.csv ]; then
  curl -sSL -o data/1950-2025_actual_tornadoes.csv \
    "https://www.spc.noaa.gov/wcm/data/1950-2025_actual_tornadoes.csv"
fi
$PY code/phase1_pole_contrast.py
$PY code/phase1_analyses.py
$PY code/phase2_spc.py
