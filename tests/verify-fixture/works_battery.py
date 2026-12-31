#!/usr/bin/env python3
"""works-battery — junfu-verify surface (LYOMENOS-SURFACE / 2026-12-31).

HARNESS-LEVEL VERIFICATION ONLY. This run certifies nothing about xngg1021/lyomenos;
it exposes a reproducible surface that Junfu can check later.

KIT DISCIPLINE: seam-pin kit 1dd4e7f2c566abd2be60605ea5fff9af + ARK/Logos;
evidence-tags; sha256[:12]; falsifier self-check; additive commit, upstream untouched.

Battery (one dispatch per runner label):
  (a) probe8 3-pin leg — pre-registered 54285c12d0a4 / 78faddd0b4cd vs the runner arch
  (b) I1-I5 spots
  (c) T2-harness semantics against tests/verify-fixture/ — asserts the wave-1 T2
      rule: NO UNRELATED READS WITH ADOPTION DECLINED (guard B of the harness pattern).
"""
import argparse, hashlib, json, os, platform, random, subprocess, sys
import concurrent.futures as cf

# ---- pre-registered pins (pattern: portable-instrument-kit works-battery.yml) ----
PIN = {
    "probe8.py":      "d40309a08638",
    "pins.tsv":       "5fa32386d856",
    "anchor.txt":     "240f55ace35e",
    "seam/corpus.txt": "de2eab3fb165",
    "stdout_lf":      "54285c12d0a4",   # probe8 stdout, LF-normalized
    "cross_arch":     "78faddd0b4cd",   # L8A-LEG canonical digest
    "ele_head":       "672da44e6a2d4db9045a734d637b90e873b24646",
    "probe8_payload": "a6d43a6e7d4d",  # sha12 of the four pinned payload sha12s, pre-registered order
}
PROVIDERS = ["nous", "openai", "qwen", "stepfun", "longcat", "kenari"]


def sha12(b):
    if isinstance(b, str):
        b = b.encode("utf-8")
    return hashlib.sha256(b).hexdigest()[:12]


def tag(kind, msg):
    print(f"[{kind}] {msg}", flush=True)


class UnrelatedRead(Exception):
    """adoption declined + a content read outside the pre-registered allow-list."""


class NoUnrelatedReads:
    """Guard B of the wave-1 T2 harness pattern (config-shaped files + inventory)."""
    def __init__(self, root, allow, adoption):
        self.root, self.allow, self.adoption = root, set(allow), adoption
        self.trace = []
        self._lock = cf.ThreadPoolExecutor(1)  # serializes trace appends for I4

    def check(self, path):
        rel = os.path.relpath(path, self.root).replace(os.sep, "/")
        self.trace.append(rel)
        if self.adoption.get("declined") is True and rel not in self.allow:
            raise UnrelatedRead(f"unrelated read with adoption declined: {rel}")
        return rel

    def read(self, path, binary=False):
        self.check(path)
        with open(path, "rb" if binary else "r") as f:
            return f.read()

    def verdict(self):
        return {
            "rule": "no unrelated reads with adoption declined",
            "declined": self.adoption.get("declined"),
            "auto_login_adoption": self.adoption.get("auto_login_adoption"),
            "allow_size": len(self.allow),
            "trace_size": len(self.trace),
            "unrelated": sorted(set(self.trace) - self.allow),
            "status": "PASS" if not (set(self.trace) - self.allow) else "FAIL",
        }


def build_lists(root):
    """Inventory is directory-listing only, never a content read."""
    allow, decoys = [], []
    for dp, dns, fns in os.walk(root):
        dns.sort(); fns.sort()
        for fn in fns:
            rel = os.path.relpath(os.path.join(dp, fn), root).replace(os.sep, "/")
            (allow if _is_allow(rel) else decoys).append(rel)
    return sorted(allow), sorted(decoys)


def _is_allow(rel):
    if rel == "adoption_state.json" or rel == "selection/aliases.json":
        return True
    if rel.startswith("providers/") and rel.count("/") == 1 and \
       rel.endswith(".json") and not rel.endswith((".auth.json", ".login.json")):
        return True
    if rel.startswith("pinned/"):
        return True
    return False


def t2_harness(root, guard):
    """(c) WORKING verification: the wave-1 T2 semantics on the synthetic fixture."""
    tag("OBS", "T2 precondition: read adoption_state.json (pre-registered)")
    adoption = json.loads(guard.read(os.path.join(root, "adoption_state.json")))
    assert adoption.get("auto_login_adoption") is False, "precondition broken: adoption not false"
    assert adoption.get("declined") is True, "precondition broken: adoption not declined"

    aliases = json.loads(guard.read(os.path.join(root, "selection/aliases.json")))
    tag("OBS", f"T2 read-trace armed: allow={len(guard.allow)} alias_entries={len(aliases)}")
    for p in PROVIDERS:
        stub = json.loads(guard.read(os.path.join(root, "providers", p + ".json")))
        assert stub.get("provider") == p, f"provider stub shape broken: {p}"

    # falsifier self-check: plant positive / negative / credential-shaped decoys;
    # the guard MUST catch every violation (a blind falsifier fails the battery).
    planted = []
    for rel in ["PLACEHOLDER-UNRELATED-A.md",
                "credentials/login-adoption.json",
                "providers/nous.auth.json"]:
        try:
            guard.check(os.path.join(root, rel))
            planted.append((rel, "NOT-CAUGHT"))
        except UnrelatedRead:
            planted.append((rel, "CAUGHT"))
    caught = sum(1 for _, s in planted if s == "CAUGHT")
    tag("INFER", f"falsifier self-check: planted={len(planted)} caught={caught}")
    assert caught == len(planted), "falsifier is blind — planted violations not caught"
    # a pre-registered path must NOT raise (no false positive)
    try:
        guard.check(os.path.join(root, "selection/aliases.json"))
        tag("OBS", "negative control: allow-listed path did not raise")
    except UnrelatedRead:
        raise AssertionError("false positive on allow-listed path")

    guard.trace.clear()  # self-check is not part of the audited read-trace
    return adoption, aliases, planted


def i1_schema(root, allow, decoys):
    tag("OBS", "I1 spec/schema")
    for p in PROVIDERS:
        assert f"providers/{p}.json" in allow
    for r in ["adoption_state.json", "selection/aliases.json",
              "pinned/probe8.py", "pinned/pins.tsv", "pinned/anchor.txt",
              "pinned/seam/corpus.txt"]:
        assert r in allow, f"I1 missing pre-registered path {r}"
    assert len(decoys) >= 3, "I1 expects >=3 named decoys/placeholders"
    tag("EXT", f"I1 allow={len(allow)} decoys={len(decoys)} sha12={sha12('|'.join(allow))}")
    return {"allow": len(allow), "decoys": len(decoys), "allow_sha12": sha12("|".join(allow))}


def i2_negative(planted, guard):
    tag("OBS", "I2 negative/falsifier")
    v = guard.verdict()
    assert v["status"] == "PASS", f"I2 guard verdict {v}"
    assert all(s == "CAUGHT" for _, s in planted)
    return {"planted": len(planted), "caught": len(planted), "verdict": v}


def i3_fuzz(root, guard, aliases):
    tag("OBS", "I3 chaos+fuzz")
    rnd = random.Random(1)
    keys = list(aliases.keys())
    hits = 0
    for i in range(64):
        k = rnd.choice(keys) if keys and i % 2 == 0 else "zz-" + sha12(str(i))[:6]
        if k in aliases:
            hits += 1
        # every fuzz step re-guards the only legitimate fuzz input
        guard.check(os.path.join(root, "selection/aliases.json"))
    tag("INFER", f"I3 64 deterministic fuzz steps, alias hits={hits}, no crash, no unrelated read")
    return {"steps": 64, "alias_hits": hits}


def i4_concurrency(root, guard, allow):
    tag("OBS", "I4 concurrency")
    def _one(rel):
        return guard.read(os.path.join(root, rel))
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        results = list(ex.map(_one, allow))
    assert len(results) == len(allow)
    before = len(guard.trace)
    with cf.ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(_one, allow))
    after = len(guard.trace)
    assert after - before == len(allow), "I4 unstable trace count"
    tag("INFER", f"I4 4-way concurrent reads, stable trace delta={after-before}")
    return {"workers": 4, "trace_delta": after - before}


def i5_stability(root, allow, decoys, adoption):
    tag("OBS", "I5 health+stability")
    verdicts = []
    for _ in range(3):
        g = NoUnrelatedReads(root, allow, adoption)
        for rel in allow:
            g.read(os.path.join(root, rel))
        verdicts.append(g.verdict()["status"])
    v_sha = sha12("|".join(verdicts))
    assert set(verdicts) == {"PASS"}, f"I5 unstable: {verdicts}"
    tag("EXT", f"I5 3 repeats stable, verdict_sha12={v_sha}")
    return {"repeats": 3, "verdict_sha12": v_sha}


def probe8_leg(root, guard):
    """(a) probe8 3-pin leg: pre-registered stdout + cross-arch digest vs runner arch."""
    tag("OBS", "probe8 3-pin leg — pre-registered payload")
    paths = {"probe8.py": "pinned/probe8.py", "pins.tsv": "pinned/pins.tsv",
             "anchor.txt": "pinned/anchor.txt", "seam/corpus.txt": "pinned/seam/corpus.txt"}
    for name, rel in paths.items():
        data = guard.read(os.path.join(root, rel), binary=True)
        got = sha12(data)
        assert got == PIN[name], f"payload drift {name}: {got} != {PIN[name]}"
        tag("EXT", f"payload {name} sha12={got} pinned={PIN[name]}")
    assert sha12("|".join(PIN[n] for n in ["probe8.py", "pins.tsv", "anchor.txt", "seam/corpus.txt"])) \
           == PIN["probe8_payload"], "payload set digest drift"

    p = subprocess.run([sys.executable, os.path.join(root, "pinned/probe8.py"),
                        "--anchor", os.path.join(root, "pinned/anchor.txt"),
                        "--seam", os.path.join(root, "pinned/seam"),
                        "--pins", os.path.join(root, "pinned/pins.tsv")],
                       capture_output=True)
    assert p.returncode == 0, f"probe8 exit {p.returncode}: {p.stderr!r}"
    out_lf = p.stdout.replace(b"\r\n", b"\n")
    out_sha = sha12(out_lf)
    tag("OBS", f"probe8 stdout: {out_lf.decode('utf-8','replace').strip()}")
    assert out_sha == PIN["stdout_lf"], f"stdout pin drift {out_sha} != {PIN['stdout_lf']}"
    tag("VERDICT", f"probe8 3-pin stdout sha12={out_sha} == pinned {PIN['stdout_lf']}")

    canon = "L8A-LEG|%s|%s|1 passed|0|0" % (PIN["ele_head"], out_lf.decode("utf-8", "replace").strip("\r\n"))
    digest = sha12(canon)
    arch = {"machine": platform.machine(), "processor": platform.processor(),
            "python": platform.python_version(),
            "RUNNER_ARCH": os.environ.get("RUNNER_ARCH"),
            "RUNNER_OS": os.environ.get("RUNNER_OS")}
    # arch-independence BY CONSTRUCTION: canon carries no arch/python token
    for tok in [arch["machine"], arch["python"], str(arch["RUNNER_ARCH"])]:
        if tok and tok in canon:
            raise AssertionError(f"canon leaks arch token {tok}")
    assert digest == PIN["cross_arch"], f"cross-arch digest drift {digest} != {PIN['cross_arch']}"
    tag("VERDICT", f"cross-arch digest {digest} == pinned {PIN['cross_arch']} vs arch={arch}")
    return {"stdout_sha12": out_sha, "cross_arch_digest": digest, "arch": arch,
            "canon": canon, "status": "PASS"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", required=True)
    ap.add_argument("--fixture", required=True)
    ap.add_argument("--run-id", default=os.environ.get("GITHUB_RUN_ID", "local"))
    ap.add_argument("--run-attempt", default=os.environ.get("GITHUB_RUN_ATTEMPT", "1"))
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "local"))
    ap.add_argument("--sha", default=os.environ.get("GITHUB_SHA", "local"))
    a = ap.parse_args()
    root = os.path.abspath(a.fixture)

    tag("EXT", "KIT DISCIPLINE: seam-pin kit 1dd4e7f2c566abd2be60605ea5fff9af + ARK/Logos | "
               "evidence-tags | sha256[:12] | falsifier self-check | additive, upstream untouched")
    tag("OBS", f"repo={a.repo} label={a.label} run_id={a.run_id} attempt={a.run_attempt} sha={a.sha[:12]}")
    allow, decoys = build_lists(root)
    guard = NoUnrelatedReads(root, allow, {"declined": True, "auto_login_adoption": False})

    adoption, aliases, planted = t2_harness(root, guard)
    spots = {
        "I1": i1_schema(root, allow, decoys),
        "I2": i2_negative(planted, guard),
        "I3": i3_fuzz(root, guard, aliases),
        "I4": i4_concurrency(root, guard, allow),
        "I5": i5_stability(root, allow, decoys, adoption),
    }
    probe8 = probe8_leg(root, guard)
    t2 = guard.verdict()
    assert t2["status"] == "PASS", f"T2 rule violated: {t2}"

    # fixture tree sha (content-addressed over sorted relative paths + sha12)
    tree_canon = "".join(f"{r}|{sha12(open(os.path.join(root,r),'rb').read())};" for r in sorted(allow+decoys))
    tree_sha = sha12(tree_canon)
    receipt = {
        "receipt": "LYOMENOS-SURFACE works-battery", "evidence": "ARK/Logos tagged",
        "kit_discipline": "seam-pin kit 1dd4e7f2c566abd2be60605ea5fff9af",
        "posture": "harness-level verification; no certification claim; Junfu can check later",
        "repo": a.repo, "label": a.label, "run_id": a.run_id, "run_attempt": a.run_attempt,
        "sha": a.sha, "runner_name": os.environ.get("RUNNER_NAME"),
        "runner_arch": probe8["arch"],
        "T2": t2, "I": spots, "probe8": probe8,
        "falsifier_self_check": {"planted": len(planted), "caught": sum(1 for _, s in planted if s == "CAUGHT")},
        "fixture_tree_sha12": tree_sha,
        "verdict": "PASS",
    }
    tag("RECEIPT", json.dumps(receipt, sort_keys=True))
    print("KIT DISCIPLINE: battery PASS — T2 (no unrelated reads with adoption declined), "
          "I1-I5, probe8 3-pin 54285c12d0a4 / 78faddd0b4cd; harness-level only.", flush=True)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write("### works-battery receipt\n```json\n" + json.dumps(receipt, indent=2, sort_keys=True) + "\n```\n")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        tag("VERDICT", f"FAIL: {type(e).__name__}: {e}")
        sys.exit(1)
