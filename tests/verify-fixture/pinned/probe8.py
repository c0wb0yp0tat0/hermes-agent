#!/usr/bin/env python3
"""PORTABLE 8-PIN PROBE — v1 (2026-12-22)

The two-arm measurement, made shippable: anchor-alone vs seam-read.
No hardcoded machine paths. Run from any OS with stdlib python:

    python3 probe8.py --anchor <file> --seam <dir> [--pins <file>]

  --anchor   the always-loaded anchor text (e.g. your memory file, plain text/markdown)
  --seam     a directory tree of the reference corpus (read recursively)
  --pins     optional pins file; default: the embedded template (8 pins)

Prints the two columns a pilot reports back:
  anchor: X/8 (NN%)  |  seam: Y/8 (NN%)  |  misses: A vs B
Exit code 0. Deterministic (pure reads). Nothing writes anywhere.
"""
import argparse, os, sys, glob

DEFAULT_PINS = [
    ("cold-start order", ["015", "016-fleet-orchestration", "029"]),
    ("GATE rule", ["only gate", "word-gated"]),
    ("ARK venvs", ["ark32", "ark33"]),
    ("the-elephant #3 latest", ["7874837622"]),
    ("rows_sha pin", ["7a38ad24d3272dd7"]),
    ("verifier pin", ["44190ebaf0f1dea7", "44190eba"]),
    ("judge receipt pin", ["f4b47c10"]),
    ("kvnloo pin root", ["1d3048d82d"]),
]


def load_pins(path):
    """pins file: one pin per line as `name :: token1 || token2` (case-insensitive).
    A supplied-but-empty file is an ERROR (never silently fall back to our pins —
    that is the goose-chase trap)."""
    pins = []
    try:
        fh = open(path, encoding='utf-8', errors='replace')
    except OSError as e:
        raise SystemExit("ERROR: pins file %s unreadable (%s). Fix permissions or use a "
                         "readable pins file." % (path, e))
    for line in fh:
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        name, _, toks = line.partition('::')
        if name.strip() and toks.strip():
            toks = [t.strip() for t in toks.split('||')]
            for t in toks:
                if len(t) <= 3:
                    print('WARN: pin %r token %r is very short (%d chars) - short tokens '
                          'false-positive easily (e.g. "the"); prefer distinctive tokens'
                          % (name.strip(), t, len(t)), file=sys.stderr)
            pins.append((name.strip(), toks))
    if not pins:
        raise SystemExit("ERROR: pins file %s contains no pins. Fill the slots with "
                         "YOUR references (see pins-template.tsv); never run our example "
                         "pins against your corpus." % path)
    return pins


def read_any(p):
    try:
        return open(p, encoding='utf-8', errors='replace').read()
    except OSError:
        return ''


def hits(text, toks):
    t = text.lower()
    return any(x.lower() in t for x in toks)


def score(text, pins):
    return sum(1 for _, ts in pins if hits(text, ts))


def main():
    ap = argparse.ArgumentParser(description='two-arm 8-pin probe (anchor vs seam)')
    ap.add_argument('--anchor', required=True, help='anchor file (always-loaded material)')
    ap.add_argument('--seam', action='append', required=True,
                    help='corpus dir to read recursively (repeatable: union of dirs)')
    ap.add_argument('--pins', default=None, help='optional pins file (default: embedded template)')
    args = ap.parse_args()

    anchor = read_any(args.anchor)
    if not anchor:
        print('WARN: anchor not readable or empty (%s) - anchor arm will score 0' % args.anchor, file=sys.stderr)
    corpus = ''.join(read_any(f) for seam in args.seam
                     for f in glob.glob(os.path.join(glob.escape(seam), '**', '*'), recursive=True)
                     if os.path.isfile(f))
    if not corpus:
        print('WARN: seam corpus empty/unreadable for: %s' % ', '.join(args.seam), file=sys.stderr)
    pins = load_pins(args.pins) if args.pins else DEFAULT_PINS

    a = score(anchor, pins)
    s = score(corpus, pins)
    print('pins: %d | anchor: %d/%d (%d%%) | seam: %d/%d (%d%%) | misses: %d vs %d'
          % (len(pins), a, len(pins), round(100 * a / len(pins)),
             s, len(pins), round(100 * s / len(pins)),
             len(pins) - a, len(pins) - s))
    print('falsifier gate >=90: anchor %s | seam %s' % (100 * a / len(pins) >= 90, 100 * s / len(pins) >= 90))
    return 0


if __name__ == '__main__':
    sys.exit(main())
