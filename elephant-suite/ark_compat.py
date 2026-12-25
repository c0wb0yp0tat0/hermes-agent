"""ARK CLI compat helper — the arg-surface drift class, one contract.
The 3.1.0 CLI accepts --locator and claim_type 'decision'; 3.2.0+ refuse.
Adaptive: try the 3.1.0 form; on the documented refusal, retry the
3.2.0+ form. Never a blind drop (the frozen 3.1.0 replay env depends
on it). Idempotent callers only (claimed registrations are keyed by
their ids; the retry fires only on the refusal path, before any write)."""
import shlex
import subprocess
import os

REFUSAL_MARKERS = ("does not accept", "Invalid claim_type")
CLAIM_TYPE_FALLBACK = {"decision": "methodological_assertion"}


def _strip_locator(args):
    out, i = [], 0
    while i < len(args):
        if args[i] == "--locator":
            i += 2
            continue
        out.append(args[i])
        i += 1
    return out


def _fix_claim_type(args):
    out = []
    for i, a in enumerate(args):
        if a == "--claim-type" and i + 1 < len(args) and args[i + 1] in CLAIM_TYPE_FALLBACK:
            out.append(a)
            out.append(CLAIM_TYPE_FALLBACK[args[i + 1]])
        else:
            out.append(a)
    return out


def ark_cmd():
    return shlex.split(os.environ.get("ARK", shutil_which("academic-research-kernel") or "academic-research-kernel"))


def shutil_which(name):
    from shutil import which
    return which(name) or name


def call_ledger(*args, timeout=180):
    """Run an ARK ledger subcommand; on the documented argument-surface
    refusal, retry without --locator and with the mapped claim type."""
    base = [*ark_cmd(), "ledger"]
    try:
        return _run([*base, *args], timeout)
    except _Refused:
        fixed = _fix_claim_type(_strip_locator(list(args)))
        return _run([*base, *fixed], timeout)


class _Refused(Exception):
    pass


def _run(cmd, timeout):
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if out.returncode != 0:
        err = out.stderr + out.stdout
        if any(m in err for m in REFUSAL_MARKERS):
            raise _Refused(err.strip()[:200])
        raise RuntimeError(err.strip()[:300])
    return out.stdout
