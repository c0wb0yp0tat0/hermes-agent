#!/bin/sh
# THE GATE — full-envelope kit, one command. Synthetic, deterministic, local-only.
set -e
cd "$(dirname "$0")"
# layout-agnostic: the repo/kit ships probes/ ; the flat gist ships the files at root
if [ -f probes/runner.py ]; then D=probes; else D=.; fi
python3 "$D/runner.py"
python3 "$D/verdict.py"
RECEIPT_SHA256=$(python3 -c "import hashlib,sys; print(hashlib.sha256(open('results/sweep.csv','rb').read()).hexdigest())")
echo "RECEIPT_SHA256: $RECEIPT_SHA256"
echo "EXPECTED_SHA256: f4b47c106a75d534ae0d8a4290e42474c4f620ae438dffaa82d4c56b6611c050"
if [ "$RECEIPT_SHA256" = "f4b47c106a75d534ae0d8a4290e42474c4f620ae438dffaa82d4c56b6611c050" ]; then
  echo "RECEIPT MATCH: CONFIRMED"
else
  echo "RECEIPT MATCH: DIVERGES"
fi
