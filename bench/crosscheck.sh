#!/bin/sh
# THE #72269 CROSS-IMPLEMENTATION BENCH — one command, every seat.
# Two independent implementations (CPython, and C under WASI) must print the
# SAME receipt for the same source state. A single differing byte diverges.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
WASM="$HERE/bg_review_coverage.wasm"
EXPECT="9f004f5a45b3219b5bda0b82cf1d212dcd4ec55bb8fbc34c93e62c95437000c5"

[ -f "$WASM" ] || { echo "missing bg_review_coverage.wasm — build it from bg_review_coverage.c:"; \
  echo "  clang --sysroot=\$SDK/share/wasi-sysroot -O2 -o bg_review_coverage.wasm bg_review_coverage.c"; exit 2; }
GOT=$(sha256sum "$WASM" | cut -d' ' -f1)
[ "$GOT" = "$EXPECT" ] || { echo "stale bg_review_coverage.wasm ($GOT) — rebuild from bg_review_coverage.c (expect $EXPECT)"; exit 2; }
echo "wasm identity OK ($GOT)"

for STATE in prefix fix main; do
  SRC="$HERE/state-$STATE.py"
  R1=$(python3 "$HERE/receipt.py" "$SRC" | grep RECEIPT_SHA256 | cut -d' ' -f2)
  R2=$(wasmedge "$WASM" < "$SRC" | grep RECEIPT_SHA256 | cut -d' ' -f2)
  [ -n "$R1" ] || { echo "$STATE: plain door printed no RECEIPT_SHA256 — harness fault"; exit 1; }
  [ -n "$R2" ] || { echo "$STATE: wasi door printed no RECEIPT_SHA256 — harness fault (wasmedge on PATH? version drift?)"; exit 1; }
  echo "$STATE plain: $R1"
  echo "$STATE wasi : $R2"
  if [ "$R1" = "$R2" ]; then
    echo "$STATE: IDENTICAL"
  else
    echo "$STATE: DIVERGED — a byte moved between the two"
    exit 1
  fi
done
echo "CROSS-IMPLEMENTATION: IDENTICAL (3/3 states)"

CS=$(wasmedge "$WASM" selftest)
PS=$(python3 -c 'import hashlib; print(" ".join(hashlib.sha256(b"a"*n).hexdigest() for n in (0,1,3,55,56,63,64,119,120,121)))')
[ "$CS" = "$PS" ] && echo "SELFTEST: IDENTICAL (10/10 edge lengths)" || { echo "SELFTEST: DIVERGED"; echo "c: $CS"; echo "p: $PS"; exit 1; }
