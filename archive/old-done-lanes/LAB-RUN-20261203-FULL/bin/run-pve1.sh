#!/bin/bash
# Phase 1 — pve1 bench, cold, from fresh copies. UTC-stamped consoles.
set -u
BASE=/root/workspace/drop/rfc143379-20261125-reply-stage
NEW=$BASE/LAB-RUN-20261203-FULL
W=$NEW/work
C=$NEW/cold
mkdir -p "$W" "$C"
# fresh copies, made this run
rm -rf "$W/gate" "$W/pilot" "$W/readkit" "$W/contour" "$W/pik"
cp -a "$BASE/GATE-KIT-20261130" "$W/gate"
cp -a "$BASE/PILOT-KIT-PHASE1" "$W/pilot"
mkdir -p "$W/readkit" && cp -a "$BASE/two-repos-20261130/read-restore-two-way-door/plain/kit/." "$W/readkit/"
cp -a "$BASE/READ-RESTORE-CONTOUR-20261130" "$W/contour"
cp -a /root/workspace/repos/portable-instrument-kit "$W/pik"
cp "$BASE/corrected-6609dac-entrypoint-linux.py" "$W/entrypoint.py"
export HERMES_REPO=/root/workspace/repos/hermes-agent
run_one() {
  local name=$1; shift
  {
    echo "UTC_START $(date -u +%FT%TZ)"
    "$@"
    local rc=$?
    echo "EXIT $rc"
    echo "UTC_END $(date -u +%FT%TZ)"
    return $rc
  } > "$C/$name-console.txt" 2>&1
}
run_one gate sh -c "cd '$W/gate' && sh RUN.sh"
echo "gate rc=$?"
run_one pilot sh -c "cd '$W/pilot' && sh RUN.sh"
echo "pilot rc=$?"
run_one readkit sh -c "cd '$W/readkit' && sh RUN.sh"
echo "readkit rc=$?"
run_one entrypoint python3 "$W/entrypoint.py"
echo "entrypoint rc=$?"
run_one contour sh -c "cd '$W/contour' && sh RUN.sh"
echo "contour rc=$?"
run_one pik sh -c "cd '$W/pik' && CYCLES=320 sh kit/run-read-restore.sh"
echo "pik rc=$?"
# falsifier: the stale-read mutant must produce FINDING and exit 1
python3 "$NEW/bin/make_stale_mutant.py" "$W/mutant-stale.py"
{
  echo "UTC_START $(date -u +%FT%TZ)"
  cd "$W/contour" && CYCLES=320 STORE_FILE="$W/mutant-stale.py" ALLOW_UNVERIFIED_STORE=1 python3 probes/read-restore-cycle-probe-contour.py
  rc=$?
  echo "EXIT $rc"
  echo "UTC_END $(date -u +%FT%TZ)"
} > "$C/falsifier-console.txt" 2>&1
echo "falsifier rc=1 expected"
sha256sum "$W/mutant-stale.py" > "$C/FALSIFIER-RC.txt"
echo "expected EXIT 1" >> "$C/FALSIFIER-RC.txt"
cd "$C" && sha256sum ./*-console.txt ./FALSIFIER-RC.txt ./MANIFEST-CHECK.txt > SHA256SUMS
sha256sum "$W/mutant-stale.py" > "$W/mutant-stale.sha256"
echo "PHASE1_DONE $(date -u +%FT%TZ)"