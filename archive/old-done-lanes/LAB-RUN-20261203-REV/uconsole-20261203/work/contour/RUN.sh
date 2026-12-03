#!/bin/sh
# READ-RESTORE CONTOUR — one command, cold. The phase-1 instrument, contour-shaped corpus.
set -e
cd "$(dirname "$0")"
if [ -f probes/read-restore-cycle-probe-contour.py ]; then D=probes; else D=.; fi
PY=${PYTHON:-python3}

echo "== host =="
uname -srm
"$PY" -V

echo "== instrument (contour variant) =="
CYCLES="${CYCLES:-320}" HERMES_REPO="${HERMES_REPO:-$PWD}" "$PY" "$D/read-restore-cycle-probe-contour.py"

echo "== comparator (identity control) =="
CYCLES="${CYCLES:-320}" REPEATS="${REPEATS:-2}" HERMES_REPO="${HERMES_REPO:-$PWD}" "$PY" "$D/fix-delta-probe.py" | tail -6
