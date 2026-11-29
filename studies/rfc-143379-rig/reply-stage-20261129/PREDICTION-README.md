# The 6609dac prediction — published copies (2026-11-28)

Two files, one disclosure:

- `PREDICTION-KVNLOO-6609DAC-ROWS.md` — the original staged bytes, 1,316 B,
  sha256 `d2016cc0354cb9cf430c15f163e92c66911b8ec5b82192d087b3735e4e9f6209`.
  Its own line 20 named `337e87d1…e0e7` — the pre-correction header's stale self-description.
- `PREDICTION-KVNLOO-6609DAC-ROWS-PUBLISHED.md` — the corrected-header copy, published with the
  follow-up comment. The prediction text block's sha256 (the bytes a cold runner hashes) is
  `07d994d2dca76f03285b17deb85b47937f427e7ca41a45bf5858a554c9d52820`.
- The same text block, as a single line to hash:

```
6609dac ROWS: 0/1028 real 0/6566 nulled | 50/50 50/50 | refused 50/50 acquired 50/50 | fcntl real | 50 trials | file sha a43818a6…1586a
```

**Ordering, disclosed:** the prediction was staged before kvnloo's run but not published or
committed when the run happened. The pre-registration claim in the reply is retracted in the
follow-up comment; from here, prediction bytes first, run receipt second, both public.
