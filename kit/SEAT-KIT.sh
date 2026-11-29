#!/usr/bin/env bash
# SEAT-KIT — put a lab seat into a known-good, receipted state for the next leg.
#
#   ./kit/SEAT-KIT.sh            # verify + stamp
#   ./kit/SEAT-KIT.sh --verify   # verify only (no writes)
#
# What "kitted" means here, concretely:
#   1. every file the kit needs is present and hashed
#   2. the instrument runs (read-restore, four arms)
#   3. the attack battery catches every mutant it should
#   4. both evidence probes produce their DECLARED verdicts on stubs
#   5. a seat receipt is printed (and written to kit/receipts/<host>.json) so the
#      seat's state is a claim with a hash, not a memory
#
# A seat that fails any check is NOT kitted, and says which check failed.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT" || { echo "FATAL: cannot cd to $ROOT"; exit 2; }
# One kit operation per seat at a time. Two concurrent installs produced a partial tree that
# still listed directory names — the worst kind of failure, because it looks like a pass.
LOCK="${TMPDIR:-/tmp}/seat-kit.lock"
exec 9>"$LOCK" || { echo "SEAT-KIT: cannot open $LOCK"; exit 2; }
if ! flock -n 9; then
    echo "SEAT-KIT: BUSY — another kit operation holds $LOCK on this seat"
    exit 4
fi

VERIFY_ONLY=0
[ "${1:-}" = "--verify" ] && VERIFY_ONLY=1

# PYTHON may be a command LINE (e.g. "uv run --no-project --python 3.15.2 -- python"),
# so it must be word-split, never quoted as a single token.
py() { ${PYTHON:-python3} "$@"; }
HOST="$(hostname 2>/dev/null || echo unknown)"
TS="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
fail=0

say() { printf '%s\n' "$*"; }
need() {
    if [ -e "$1" ]; then say "  present  $1"; else say "  MISSING  $1"; fail=1; fi
}

say "SEAT-KIT  host=$HOST  ts=$TS"
say "python: $(py -V 2>&1)"

# 1. files
say "-- files"
for f in \
    kit/READ-RESTORE.md \
    kit/run-read-restore.sh \
    kit/run-attack-battery.sh \
    kit/mutants/make_mutants.py \
    kit/receipt-gate.sh \
    kit/receipt-audit.py \
    kit/escalation-evidence/stub-auditor.py \
    kit/escalation-evidence/stub-goodmonitor.py \
    kit/escalation-evidence/stub-monitor.py \
    kit/escalation-evidence/responder-nous.py \
    kit/wasm/scorer.wasm \
    probes/read-restore-cycle-probe.py \
    probes/escalation-evidence.py \
    probes/enforcement-evidence.py
do need "$f"; done

# 1b. manifest: a partial extract lists directory names but fails here, by filename
say "-- manifest"
if [ -f kit/MANIFEST.sha256 ]; then
    MISSING=$(cd "$ROOT" && sha256sum -c kit/MANIFEST.sha256 2>/dev/null | grep -c 'FAILED open or read')
    BAD=$(cd "$ROOT" && sha256sum -c kit/MANIFEST.sha256 2>/dev/null | grep -c 'FAILED$')
    say "  files=$(wc -l < kit/MANIFEST.sha256) missing=$MISSING mismatched=$BAD"
    if [ "$MISSING" != "0" ] || [ "$BAD" != "0" ]; then
        (cd "$ROOT" && sha256sum -c kit/MANIFEST.sha256 2>/dev/null | grep -E 'FAILED' | head -5)
        say "  (SEAT-KIT.sh and MANIFEST.sha256 are excluded: a file cannot certify itself)"
        fail=1
    fi
else
    say "  no manifest"; fail=1
fi

# 2. instrument
say "-- instrument (read-restore, 60 cycles)"
OUT=$(CYCLES=60 py probes/read-restore-cycle-probe.py 2>&1) || true
INSTR=$(printf '%s' "$OUT" | grep -aoE 'RECEIPT_SHA256: [0-9a-f]{64}' | tail -1)
IV=$(printf '%s' "$OUT" | grep -aoE 'RESULT: (ALL PASS|FINDING|HARNESS-FAULT)' | tail -1)
say "  ${INSTR:-no receipt}  ${IV:-no verdict}"
[ "${IV:-}" = "RESULT: ALL PASS" ] || { say "  instrument did not pass"; fail=1; }

# 3. attack battery
say "-- attack battery"
AB=$(bash kit/run-attack-battery.sh 2>&1) || true
ABV=$(printf '%s' "$AB" | grep -aoE 'BATTERY: ALL CASES CAUGHT|BATTERY: [0-9]+ FAIL' | tail -1)
say "  ${ABV:-no verdict}"
[ "${ABV:-}" = "BATTERY: ALL CASES CAUGHT" ] || { say "  battery did not catch every case"; fail=1; }

# 4. the two probes, on declared stubs
say "-- probes (declared stub verdicts)"
chk() { # label expected responder probe
    local label=$1 want=$2 resp=$3 probe=$4 got
    got=$(KAREN_RESPONDER="$PYTHON $resp" py "$probe" 2>&1 | grep -aoE 'RESULT: (ALL PASS|FINDING|HALL-MONITOR|HARNESS-FAULT|INCONCLUSIVE)' | tail -1)
    printf '  %-26s expected=%-14s got=%s\n' "$label" "$want" "${got:-none}"
    [ "$got" = "RESULT: $want" ] || fail=1
}
chk "escalation (auditor)"     "ALL PASS" kit/escalation-evidence/stub-auditor.py    probes/escalation-evidence.py
chk "enforcement (good)"       "ALL PASS" kit/escalation-evidence/stub-goodmonitor.py probes/enforcement-evidence.py
chk "enforcement (hall)"       "FINDING"  kit/escalation-evidence/stub-monitor.py     probes/enforcement-evidence.py

# 5. receipt
KIT_SHA=$(find kit probes -type f \( -name '*.py' -o -name '*.sh' -o -name '*.md' -o -name '*.wasm' \) \
          -print0 2>/dev/null | sort -z | xargs -0 sha256sum 2>/dev/null | sha256sum | cut -d' ' -f1)
RECEIPT=$(py - "$HOST" "$TS" "$KIT_SHA" "$fail" <<'PY'
import hashlib, json, sys
host, ts, kit_sha, fail = sys.argv[1:5]
d = {"host": host, "ts": ts, "kit_sha256": kit_sha, "kitted": fail == "0"}
print(hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest())
PY
)
say "-- seat receipt"
say "  kit_sha256    $KIT_SHA"
say "  SEAT_RECEIPT  $RECEIPT"
say "  kitted        $([ $fail -eq 0 ] && echo YES || echo NO)"

if [ $VERIFY_ONLY -eq 0 ] && [ $fail -eq 0 ]; then
    mkdir -p kit/receipts
    py - "$HOST" "$TS" "$KIT_SHA" "$RECEIPT" <<'PY'
import json, sys
host, ts, kit_sha, receipt = sys.argv[1:5]
open(f"kit/receipts/{host}.json", "w").write(json.dumps(
    {"host": host, "ts": ts, "kit_sha256": kit_sha, "seat_receipt_sha256": receipt,
     "kitted": True}, indent=2) + "\n")
PY
    say "  wrote kit/receipts/$HOST.json"
fi

if [ $fail -ne 0 ]; then say "SEAT-KIT: NOT KITTED"; exit 1; fi
say "SEAT-KIT: KITTED"
