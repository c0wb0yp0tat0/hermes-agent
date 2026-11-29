#!/usr/bin/env bash
# LAB-REPORT — one receipt for the whole lab.
#
#   kit/lab-report.sh                      # the seats in $LAB_SEATS, or the built-in list
#   LAB_SEATS="chip@192.168.1.243 cpi@192.168.1.202" kit/lab-report.sh
#
# For each seat: pull its profile (arch/cores/RAM/SIMD-relevant fields), whether the kit is present,
# and the kit hash. Emit one JSON array plus a combined digest, so a claim about the lab is one hash
# rather than a memory. Seats that do not answer are recorded as unreachable — never omitted.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(dirname "$HERE")
SEATS=${LAB_SEATS:-"chip@192.168.1.243 cpi@192.168.1.202"}
OUT=${LAB_REPORT_OUT:-$ROOT/kit/receipts/lab-report.json}
mkdir -p "$(dirname "$OUT")"

rows=""
for s in $SEATS; do
    host=${s%%@*}
    prof=$(sshpass -p "$host" ssh -o ConnectTimeout=8 -o StrictHostKeyChecking=no \
             -o UserKnownHostsFile=/dev/null -o BatchMode=no "$s" \
             "cd ~/lab-kit 2>/dev/null && bash kit/seat-profile.sh --json 2>/dev/null; \
              cat ~/lab-kit/kit/receipts/*.json 2>/dev/null | head -1" 2>/dev/null)
    if [ -z "$prof" ]; then
        rows="$rows{\"seat\":\"$s\",\"reachable\":false},"
        echo "UNREACHABLE  $s" >&2
        continue
    fi
    json=$(printf '%s' "$prof" | head -1)
    receipt=$(printf '%s' "$prof" | grep -o '"seat_receipt_sha256": *"[0-9a-f]*"' | grep -o '[0-9a-f]\{64\}' | head -1)
    rows="$rows{\"seat\":\"$s\",\"reachable\":true,\"profile\":$json,\"seat_receipt\":\"${receipt:-none}\"},"
    echo "REACHABLE    $s  receipt=${receipt:-none}" >&2
done

BODY="{\"ts\":\"$(date -u +%Y-%m-%dT%H:%M:%SZ)\",\"seats\":[${rows%,}]}"
DIGEST=$(printf '%s' "$BODY" | sha256sum | cut -d' ' -f1)
printf '%s\n' "$BODY" > "$OUT"
printf 'LAB_RECEIPT_SHA256: %s\n' "$DIGEST"
printf 'wrote %s\n' "$OUT"
