#!/bin/sh
# write-gate.sh — PIK GPS-clock: gate timed writes on the discipline verdict.
# A write whose timestamp cannot be traced to a disciplined clock is REFUSED
# (provenance fail-closed, the rig's L0 rule, made standalone).
# Master-side verdicts: NMEA-BOUNDARY-OK | PPS-REAL | TIM-TP-OK.
# Instrument-side verdicts: CLOCK-VERIFIED | CLOCK-DRIFT | CLOCK-UNVERIFIED.
# Usage: write-gate.sh <verdict-line> <stamp> [<-allow-unsigned>]
set -u
V="$1"; STAMP="$2"; ALLOW_UNSIGNED="${3:-no}"
case "$V" in
    *NMEA-BOUNDARY-OK*|*PPS-REAL*|*TIM-TP-OK*|*CLOCK-VERIFIED*)
        echo "WRITE-GATE: ALLOW (disciplined clock, stamp=$STAMP)"; exit 0 ;;
    *CLOCK-DRIFT*)
        echo "WRITE-GATE: REFUSE (stamp=$STAMP from a drifting clock: $V)"; exit 1 ;;
    *UNSUPPORTED*|*NOT-FOUND*|*NO-SIGNAL*|*CLOCK-UNVERIFIED*)
        if [ "$ALLOW_UNSIGNED" = "yes" ]; then
            echo "WRITE-GATE: ALLOW-UNSIGNED (opt-in, stamp carries NO clock provenance)"; exit 0
        fi
        echo "WRITE-GATE: REFUSE (stamp=$STAMP not traceable to a disciplined clock)"; exit 1 ;;
    *)
        echo "WRITE-GATE: REFUSE (unrecognized verdict: $V)"; exit 1 ;;
esac
