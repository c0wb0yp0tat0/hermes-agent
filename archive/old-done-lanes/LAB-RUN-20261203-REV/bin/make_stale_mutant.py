#!/usr/bin/env python3
"""Build the deterministic stale-read mutant used by the falsifier arm.

The store bytes come from the pinned commit in the local hermes-agent checkout;
the only edit is a no-op return at the top of load_from_disk. The probe must
then report stale reads and RESULT: FINDING. If it does not, the instrument is
broken, not the store.
"""
import subprocess
import sys
from pathlib import Path

REPO = "/root/workspace/repos/hermes-agent"
PIN = "6609dacba951d51cdd880ac1031e546dd7fac289"
src = subprocess.run(["git", "-C", REPO, "show", f"{PIN}:tools/memory_tool_store.py"],
                     capture_output=True, text=True, check=True).stdout
old = '        for target in ("memory", "user"):\n            path = self._path_for(target)'
new = ('        return  # MUTANT: no-op load_from_disk (stale-read falsifier)\n'
       '        for target in ("memory", "user"):\n            path = self._path_for(target)')
assert old in src, "pin shape changed; refusing to guess a mutant"
out = Path(sys.argv[1])
out.write_text(src.replace(old, new, 1), encoding="utf-8")
print(out)