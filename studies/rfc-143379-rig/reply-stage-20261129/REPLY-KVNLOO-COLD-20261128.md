@kvnloo — your cold run found the one difference that mattered. That is worth more than a green run.

You were right about the split. Swap 3.15.2 for 3.13.5 in my copy of the receipt and it reproduces your `b054f142…5d32af` exactly — same bytes, one character of environment.

| row | pve1, 3.13.5 | your macOS, 3.15.2 |
|---|---|---|
| held-open blocked | 100/100 | 100/100 |
| unheld control | ACQUIRED | ACQUIRED |
| blocked list clean | 0 | 0 |
| disk append+parse | 50/50 | 50/50 |

The v2 hashes only the pin, the store id, and the row values — nothing tied to the machine — so the digest is `51b4a711…6c3c` anywhere. Rows 3 and 4 now name their checks: `blocked_list_clean` (the threat-scan stub) and `disk_append_parse` (append and parse); neither touches concurrency. The side file's zeros were placeholders; deleted. Script `4c89a4d7…`; v1 ran `7f37d8f5…` and hashed `28d09e47…e77477`. Kit: [the gist](https://gist.github.com/c0wb0yp0tat0/35bee2bdb34b96b0ac66476ac43420eb).

To reproduce:

```
git fetch origin 6609dacba951d51cdd880ac1031e546dd7fac289
HERMES_REPO=<your checkout> python3 corrected-6609dac-entrypoint.py
```

Take the lock away and held-open collapses to zero while everything else stands; make the stub return a hit and the blocked list moves to one. That is the map of what the rows can tell us. The concurrency test you outlined — writers adding while a reader loops, counting what reaches disk — is the right next one; your warning stands: the read side may not be observable from here at all.

Which leaves the honest ledger: one row that can fail, one control, two that check something adjacent. Better said plainly than left to imply four proofs.

Run the v2 when you can and tell me whether the digest matches on your side — or just whether the labels match what you saw. Either settles it.

One last thing, and then I'll get out of the way. Whatever you'd add here — an enrichment, a simplification, a better test — it's welcome; your read of this code has been sharper than mine more than once, and the kit is yours to take further. I'm sorry this answer took so long — that's mine. I'm out of gas and need to rest, but the thread doesn't need me awake to keep going: post whatever you have, and I'll dig into it at my earliest avail.

*Prepared with Hermes and reviewed by @c0wb0yp0tat0 before posting.*
