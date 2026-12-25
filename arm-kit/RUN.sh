#!/bin/sh
# DISTINCT-ITEM SURVIVAL ARM -- one command, cold, local only.
#   sh RUN.sh
# POSIX sh. No sha256sum (macOS has shasum at best; every digest is hashlib in-process).
# Nothing leaves this machine. results/SIDE-ENV.txt is written but never hashed into the block.
#
# Exit codes: 0 = arm CONFIRMED (twice, identical digests) | 1 = divergence, finding,
# or a harness that did not complete | 2+ = the arm's own verdict code, passed through.
#
#   sh RUN.sh                                   one stratum: the interpreter on PATH
#   PYTHON=python3.9 sh RUN.sh                  name the stratum
#   PYTHON=python3.9 PYTHON2=python3 sh RUN.sh  two strata + the runtime-invariance test
#
# An interpreter IS a stratum. Strata are reported per stratum and never pooled
# (portable-instrument-kit EVIDENCE.md:82-85): a pooled green describes where you looked,
# not the machine. Per-run logs and SIDE-ENV land in results/strata/ so the claim can be
# checked after the fact instead of re-run on trust.
cd "$(dirname "$0")" || exit 1

PY=${PYTHON:-python3}
PY2=${PYTHON2:-}
STAMP=$(date -u +%Y%m%dT%H%M%SZ)

# the one pasteable block for a run that produced no verdict. A dead instrument must
# never be able to look like a disagreement (or like a green).
fallback() {
  echo "======================= RECEIPT (paste this) ======================="
  echo "RECEIPT MATCH: DIVERGES  ($1)"
  echo "PASTE:         this block, either way"
  echo "==================================================================="
}

if ! command -v "$PY" >/dev/null 2>&1; then
  fallback "no python3 on PATH; set PYTHON=/path/to/python3"
  exit 1
fi

mkdir -p results results/strata
TAG1="s1-$(printf '%s' "$PY" | tr '/.' '__')"
{ uname -srm; command -v "$PY"; "$PY" -V; date -u +%Y-%m-%dT%H:%M:%SZ; } \
  > "results/strata/run-$STAMP-$TAG1.SIDE-ENV.txt" 2>/dev/null || true
cp "results/strata/run-$STAMP-$TAG1.SIDE-ENV.txt" results/SIDE-ENV.txt 2>/dev/null || true

# capture, do not stream: the verdict is read from the text the arm printed.
OUT=$("$PY" arm.py 2>&1)
RC=$?
printf '%s\n' "$OUT"
printf '%s\n' "$OUT" > "results/strata/run-$STAMP-$TAG1.log"
cp results/sweep-distinct.csv "results/strata/run-$STAMP-$TAG1.sweep-distinct.csv" 2>/dev/null || true
cp results/dose-k.csv "results/strata/run-$STAMP-$TAG1.dose-k.csv" 2>/dev/null || true

# A receipt is TWO tokens: the verdict word AND a digest the arm measured. One word
# alone is a literal anyone can echo (portable-instrument-kit COUNTERS.md:17-20).
has=1
case "$OUT" in *"RECEIPT MATCH:"*) : ;; *) has=0 ;; esac
case "$OUT" in *"ARM_SHA256:"*) : ;; *) has=0 ;; esac

if [ "$RC" -ne 0 ]; then
  if [ "$has" -eq 1 ]; then
    exit "$RC"          # the instrument reached a verdict; pass its code through
  fi
  fallback "instrument did not complete; see traceback above"
  exit 1
fi

if [ "$has" -ne 1 ]; then
  # exit 0 with no receipt is the silent green: a delivery, not a result.
  fallback "instrument exited 0 without a receipt; a silent green is not a green"
  exit 1
fi

# determinism: one green has a 58% chance of being luck (EVIDENCE.md:79). A second
# run is cheap here (deterministic, no network); identical digests are the test, and
# a difference is a harness fault -- printed as one, never swallowed.
dig() { printf '%s\n' "$1" | sed -n 's/^ARM_SHA256: *//p;s/^DOSE_SHA256: *//p' | tr '\n' ' '; }
D1=$(dig "$OUT")
OUT2=$("$PY" arm.py 2>&1)
RC2=$?
D2=$(dig "$OUT2")

if [ "$RC2" -ne 0 ] || [ "$D1" != "$D2" ] || [ -z "$D1" ]; then
  fallback "not reproducible across two runs (run1 '$D1' rc 0 vs run2 '$D2' rc $RC2)"
  exit 1
fi
echo "REPEAT:        2 runs, ARM/DOSE digests identical -> $D1"

# ---- runtime invariance: one interpreter is one stratum ---------------------
# The only claim made here is the one the digests support: the same pinned tree, at the
# same cycle counts, printed the same ARM/DOSE digests on a second interpreter. Nothing
# is pooled -- if the two strata differ, that is printed as a divergence, and the reading
# order stays README.md:71-72: different pin, then different cycle count, then a finding.
if [ -n "$PY2" ]; then
  if ! command -v "$PY2" >/dev/null 2>&1; then
    fallback "PYTHON2=$PY2 not on PATH; the invariance test did not run"
    exit 1
  fi
  TAG2="s2-$(printf '%s' "$PY2" | tr '/.' '__')"
  { uname -srm; command -v "$PY2"; "$PY2" -V; date -u +%Y-%m-%dT%H:%M:%SZ; } \
    > "results/strata/run-$STAMP-$TAG2.SIDE-ENV.txt" 2>/dev/null || true
  OUT2X=$("$PY2" arm.py 2>&1)
  RC3=$?
  printf '%s\n' "$OUT2X" > "results/strata/run-$STAMP-$TAG2.log"
  cp "results/strata/run-$STAMP-$TAG2.SIDE-ENV.txt" results/SIDE-ENV.txt 2>/dev/null || true
  cp results/sweep-distinct.csv "results/strata/run-$STAMP-$TAG2.sweep-distinct.csv" 2>/dev/null || true
  cp results/dose-k.csv "results/strata/run-$STAMP-$TAG2.dose-k.csv" 2>/dev/null || true
  D3=$(dig "$OUT2X")
  V1=$(printf '%s\n' "$OUT"   | sed -n 's/^PYTHON: *//p' | head -1)
  V2=$(printf '%s\n' "$OUT2X" | sed -n 's/^PYTHON: *//p' | head -1)
  printf 'STRATUM 1      %-22s ARM/DOSE %s\n' "$V1" "$D1"
  printf 'STRATUM 2      %-22s ARM/DOSE %s\n' "$V2" "$D3"
  if [ "$RC3" -ne 0 ] || [ "$D1" != "$D3" ] || [ -z "$D3" ]; then
    fallback "runtime divergence across strata ($V1 [$D1] vs $V2 [$D3] rc $RC3)"
    exit 1
  fi
  echo "RUNTIME-MATCH: CONFIRMED  ARM/DOSE identical across 2 interpreter strata, reported per"
  echo "               stratum, never pooled: $V1  |  $V2"
  exit 0
fi
echo "RUNTIME-MATCH: NOT-RUN    (one stratum; name PYTHON2=<interpreter> for the invariance test)"
exit 0
