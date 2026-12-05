#!/usr/bin/env python3
"""The Python door of the #72269 cross-implementation bench.
Prints the same RECEIPT_SHA256 the C/WASI leg prints for the same source:
sha256 over the coverage line. A single differing byte diverges them.
"""
import sys, hashlib

CLASSES = [
    "Environment-dependent failures",
    "Negative claims about tools",
    "Session-specific transient errors",
    "One-off task narratives",
    "Unresolved failures",
]
src = open(sys.argv[1], encoding="utf-8").read()
line = " ".join("1" if kw in src else "0" for kw in CLASSES)
print(f"COVERAGE: {line}")
print(f"RECEIPT_SHA256: {hashlib.sha256(line.encode()).hexdigest()}")
