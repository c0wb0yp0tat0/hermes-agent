#!/usr/bin/env bash
# probe8 lab-check bundle: synthetic corpus + anchor, run on any seat
set -e
B=$(mktemp -d)
mkdir -p "$B/corpus/sub"
cat > "$B/anchor.txt" <<'EOF'
only gate, word-gated. cold-start order 015. ARK venvs live at /root/venvs/ark32. elephant number 7874837622.
EOF
printf 'only gate and word-gated doctrine? no. no pins of receipts here.\n' > "$B/corpus/sub/a.md"
printf 'rows: 7a38ad24d3272dd7 verifier 44190ebaf0f1dea7 hops 0.99 judge f4b47c10 pin root 1d3048d82d\n' > "$B/corpus/sub/b.md"
printf 'cold-start order: 015 016-fleet-orchestration then 029. ARK venvs /root/venvs/ark32 and ark33. cluster pin 1d3048d82d.\n' > "$B/corpus/sub/c.md"
printf 'elephant #3 latest: 7874837622 only gate word-gated gate rule carries.\n' > "$B/corpus/corpus.md"
printf 'still the gate rule and the elephant number 7874837622 for good measure.\n' > "$B/corpus/sub/d.md"
cat > "$B/pins.tsv" <<'EOF'
cold-start order :: 015 || 016-fleet-orchestration || 029
GATE rule :: only gate || word-gated
ARK venvs :: /root/venvs/ark32 || ark33
the-elephant #3 latest :: 7874837622
rows_sha pin :: 7a38ad24d3272dd7
verifier pin :: 44190ebaf0f1dea7 || 44190eba
judge receipt pin :: f4b47c10
kvnloo pin root :: 1d3048d82d
EOF
cp /dev/null "$B/empty.tsv"
echo "=== EXPECT: anchor 4/8 seam 8/8 ==="
python3 probe8.py --anchor "$B/anchor.txt" --seam "$B/corpus" --pins "$B/pins.tsv"
echo "=== EXPECT: hard error (empty pins file) ==="
python3 probe8.py --anchor "$B/anchor.txt" --seam "$B/corpus" --pins "$B/empty.tsv" || true; echo "exit: $?"
rm -rf "$B"
