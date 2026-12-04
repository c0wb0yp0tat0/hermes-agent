#!/bin/sh
# uConsole R-01 seat run, 2026-12-03. Fresh kit copies only; UTC stamps on every leg.
set -u
RUN=$(cd "$(dirname "$0")" && pwd)
WORK=$RUN/work
COLD=$RUN/cold
mkdir -p "$COLD"
export HERMES_REPO="${HERMES_REPO:-$HOME/h-rig}"
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

{
  echo "UTC $(stamp)"
  echo "HOST $(hostname)"
  uname -a
  cat /etc/os-release
  python3 -V
  python3 -c 'import sys,platform; print("python_build:", sys.version); print("machine:", platform.machine())'
  echo "cores: $(nproc)"
  grep -m1 -i 'model name' /proc/cpuinfo 2>/dev/null || true
  free -m
  df -h "$HOME"
  echo "HERMES_REPO=$HERMES_REPO"
  git -C "$HERMES_REPO" cat-file -t 6609dacba951d51cdd880ac1031e546dd7fac289
  git -C "$HERMES_REPO" show 6609dacba951d51cdd880ac1031e546dd7fac289:tools/memory_tool_store.py | sha256sum
} > "$COLD/SEAT-INVENTORY.txt" 2>&1

echo "SEAT-RUN-START $(stamp)"

# 1) gate kit, full envelope, cold
{
  echo "UTC_START $(stamp)"; echo "LEG gate"; echo "CMD sh RUN.sh"
  cd "$WORK/gate" && sh RUN.sh
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/gate-console.txt" 2>&1
cp "$COLD/gate-console.txt" "$WORK/gate-console.txt"
echo "gate done $(stamp)"

# 2) phase-1 pilot kit, cold
{
  echo "UTC_START $(stamp)"; echo "LEG pilot"; echo "CMD sh RUN.sh"
  cd "$WORK/pilot" && sh RUN.sh
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/pilot-console.txt" 2>&1
cp "$COLD/pilot-console.txt" "$WORK/pilot-console.txt"
echo "pilot done $(stamp)"

# 3) separately filed plain read kit, cold
{
  echo "UTC_START $(stamp)"; echo "LEG readkit"; echo "CMD sh RUN.sh"
  cd "$WORK/readkit" && sh RUN.sh
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/readkit-console.txt" 2>&1
cp "$COLD/readkit-console.txt" "$WORK/readkit-console.txt"
echo "readkit done $(stamp)"

# 4) corrected 6609dac entrypoint, cold
mkdir -p "$WORK/entry"
{
  echo "UTC_START $(stamp)"; echo "LEG entrypoint"; echo "CMD HERMES_REPO=$HERMES_REPO python3 entrypoint.py"
  cd "$WORK/entry" && HERMES_REPO="$HERMES_REPO" python3 "$WORK/entrypoint.py"
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/entrypoint-console.txt" 2>&1
cp "$COLD/entrypoint-console.txt" "$WORK/entrypoint-console.txt"
side=$(awk '/SIDE-ENV-DATE \(unhashed\):/{print $NF}' "$COLD/entrypoint-console.txt" | tail -1)
if [ -n "${side:-}" ] && [ -f "$side" ]; then
  cp "$side" "$WORK/entrypoint-side.json"
  cp "$(dirname "$side")/HASHED-RECEIPT-20261128.json" "$WORK/entrypoint-receipt.json"
fi
echo "entrypoint done $(stamp)"

# 5) contour instrument + identity comparator, cold
{
  echo "UTC_START $(stamp)"; echo "LEG contour"; echo "CMD CYCLES=320 HERMES_REPO=$HERMES_REPO sh RUN.sh"
  cd "$WORK/contour" && CYCLES=320 HERMES_REPO="$HERMES_REPO" sh RUN.sh
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/contour-console.txt" 2>&1
cp "$COLD/contour-console.txt" "$WORK/contour-console.txt"
side=$(awk '/SIDE-ENV-DATE \(unhashed\):/{print $NF}' "$COLD/contour-console.txt" | tail -1)
[ -n "${side:-}" ] && [ -f "$side" ] && cp "$side" "$WORK/contour-side.json"
echo "contour done $(stamp)"

# 6) portable-instrument-kit cross-check, cold (same pinned store via HERMES_REPO)
{
  echo "UTC_START $(stamp)"; echo "LEG pik"; echo "CMD CYCLES=320 HERMES_REPO=$HERMES_REPO sh kit/run-read-restore.sh"
  cd "$WORK/pik" && CYCLES=320 HERMES_REPO="$HERMES_REPO" sh kit/run-read-restore.sh
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/pik-console.txt" 2>&1
cp "$COLD/pik-console.txt" "$WORK/pik-console.txt"
side=$(awk '/SIDE-ENV-DATE \(unhashed\):/{print $NF}' "$COLD/pik-console.txt" | tail -1)
[ -n "${side:-}" ] && [ -f "$side" ] && cp "$side" "$WORK/pik-side.json"
echo "pik done $(stamp)"

# 7) adversarial arm: deterministic stale-read mutant, built from the pinned bytes
python3 - > "$WORK/mutant-build.txt" 2>&1 <<'PY'
import subprocess
from pathlib import Path
repo = "/home/cpi/h-rig"
pin = "6609dacba951d51cdd880ac1031e546dd7fac289"
src = subprocess.run(["git", "-C", repo, "show", f"{pin}:tools/memory_tool_store.py"],
                     capture_output=True, text=True, check=True).stdout
old = '        for target in ("memory", "user"):\n            path = self._path_for(target)'
new = ('        return  # MUTANT: no-op load_from_disk (stale-read falsifier)\n'
       '        for target in ("memory", "user"):\n            path = self._path_for(target)')
assert old in src, "pin shape changed; refusing to guess a mutant"
out = Path("/home/cpi/lab-20261203-full/LAB-RUN/work/mutant-stale.py")
out.write_text(src.replace(old, new, 1), encoding="utf-8")
print(out)
PY
echo "f4ddc1b24111971f0693b6b2cc633baf36c4c5847f9c358bdb8435c8c2d5a66f  $WORK/mutant-stale.py" | sha256sum -c - > "$WORK/mutant-sha-check.txt" 2>&1
{
  echo "UTC_START $(stamp)"; echo "LEG falsifier"; echo "CMD STORE_FILE=mutant-stale.py ALLOW_UNVERIFIED_STORE=1 CYCLES=50 contour probe"
  cd "$WORK/contour" && STORE_FILE="$WORK/mutant-stale.py" ALLOW_UNVERIFIED_STORE=1 CYCLES=50 HERMES_REPO="$HERMES_REPO" python3 probes/read-restore-cycle-probe-contour.py
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/falsifier-console.txt" 2>&1
cp "$COLD/falsifier-console.txt" "$WORK/falsifier-console.txt"
echo "falsifier done $(stamp)"

# 8) artifact hashes + the seat's own ts-free deterministic-row receipt
cd "$RUN"
sha256sum work/gate/results/sweep.csv work/pilot/receipt.json work/readkit/receipt.json \
          work/entrypoint-receipt.json work/contour-console.txt work/pik-console.txt \
          work/mutant-stale.py cold/falsifier-console.txt > cold/SHA256SUMS 2>&1
grep -h 'RECEIPT_SHA256' cold/contour-console.txt cold/pik-console.txt cold/entrypoint-console.txt cold/falsifier-console.txt >> cold/SHA256SUMS 2>/dev/null || true
grep -h 'DELTA_RECEIPT_SHA256' cold/contour-console.txt cold/pik-console.txt >> cold/SHA256SUMS 2>/dev/null || true
python3 "$RUN/seat_rows.py" > "$COLD/seat-receipt-console.txt" 2>&1
rc=$?
echo "SEAT_ROWS_EXIT $rc"

# 9) WASI transport leg (xngg issuecomment-7381137630): static wasm3 on this riscv64 seat.
#    WasmEdge has no riscv64 build and Node is absent; the shipped static wasm3 is the transport.
{
  echo "UTC_START $(stamp)"; echo "LEG wasi"; echo "CMD wasi_legs.py --runtime wasm3 (riscv64 static)"
  cd "$RUN" && python3 "$RUN/wasi_legs.py" --run-dir "$RUN" --seat uconsole \
    --module-dir "$WORK/wasi-kit/kit/wasm" --record-dir "$WORK/wasi-record" \
    --runtime wasm3="$RUN/wasm3-riscv64"
  rc=$?; echo "UTC_END $(stamp)"; echo "EXIT $rc"
} > "$COLD/wasi-console.txt" 2>&1
cat "$COLD/wasi-console.txt"
echo "wasi done $(stamp)"

echo "SEAT-RUN-END $(stamp) rc=$rc"
exit $rc