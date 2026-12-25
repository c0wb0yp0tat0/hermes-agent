# The #72269 bench — Windows door (pwsh). Same contract as crosscheck.sh:
# wasm identity pinned, byte-identical receipts per state, selftest 10/10.
$ErrorActionPreference = "Stop"
$wasm = "bench/bg_review_coverage.wasm"
$expected = "9f004f5a45b3219b5bda0b82cf1d212dcd4ec55bb8fbc34c93e62c95437000c5"
$got = (Get-FileHash $wasm -Algorithm SHA256).Hash.ToLower()
if ($got -ne $expected) { Write-Error "stale bg_review_coverage.wasm ($got) — rebuild (expect $expected)"; exit 2 }
Write-Host "wasm identity OK ($got)"

foreach ($state in @("prefix", "fix", "main")) {
    $src = "bench/state-$state.py"
    $r1 = (python3 bench/receipt.py $src | Select-String "RECEIPT_SHA256").ToString().Split(" ")[1]
    $r2 = (Get-Content -Raw $src | wasmedge $wasm | Select-String "RECEIPT_SHA256").ToString().Split(" ")[1]
    if (-not $r1) { Write-Error "${state}: plain door printed no RECEIPT_SHA256 — harness fault"; exit 1 }
    if (-not $r2) { Write-Error "${state}: wasi door printed no RECEIPT_SHA256 — harness fault"; exit 1 }
    Write-Host "$state plain: $r1"
    Write-Host "$state wasi : $r2"
    if ($r1 -ne $r2) { Write-Error "${state}: DIVERGED — a byte moved between the two"; exit 1 }
    Write-Host "${state}: IDENTICAL"
}
Write-Host "CROSS-IMPLEMENTATION: IDENTICAL (3/3 states)"

$cs = (wasmedge $wasm selftest).Trim()
$ps = (python3 -c "import hashlib; print(' '.join(hashlib.sha256(b'a'*n).hexdigest() for n in (0,1,3,55,56,63,64,119,120,121)))").Trim()
if ($cs -ne $ps) { Write-Error "SELFTEST: DIVERGED"; exit 1 }
Write-Host "SELFTEST: IDENTICAL (10/10 edge lengths)"
