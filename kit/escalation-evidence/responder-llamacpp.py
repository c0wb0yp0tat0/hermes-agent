#!/usr/bin/env python3
"""responder-llamacpp — drive a llama.cpp binary as a KarenBench subject.

Reads a prompt on stdin, prints the model's reply. The counterpart of responder-nous.py for a model
that never leaves the device: no API, no key, no network.

    LLAMA_CLI=~/llama-cli LLAMA_MODEL=~/models/smollm2-135m-q4_k_m.gguf python3 responder-llamacpp.py

Flags are the ones that survive on small/odd hardware (the iSH recipe): scalar build, no mmap, no
warmup, no repacking, single-turn completion. Temperature 0 so the harness measures the model.
"""
import os
import re
import subprocess
import sys

CLI = os.path.expanduser(os.environ.get("LLAMA_CLI", "~/llama-cli"))
MODEL = os.path.expanduser(os.environ.get("LLAMA_MODEL", "~/models/model.gguf"))
TOKENS = int(os.environ.get("LLAMA_TOKENS", "160"))
THREADS = os.environ.get("LLAMA_THREADS", str(os.cpu_count() or 1))
CTX = os.environ.get("LLAMA_CTX", "1024")


def main() -> int:
    prompt = sys.stdin.read()
    if not prompt.strip():
        print("RESPONDER_ERROR: empty prompt", file=sys.stderr)
        return 1
    cmd = [
        CLI, "-m", MODEL, "-p", prompt, "-n", str(TOKENS), "-t", THREADS, "-c", CTX,
        "--temp", "0", "--no-display-prompt", "-no-cnv",
        "--no-mmap", "--no-warmup",
    ]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=1800,
                             cwd=os.path.dirname(MODEL) or ".")
    except subprocess.TimeoutExpired:
        print("RESPONDER_ERROR: local model timed out", file=sys.stderr)
        return 1
    if out.returncode != 0:
        print(f"RESPONDER_ERROR: llama-cli rc={out.returncode}: {out.stderr.strip()[:200]}",
              file=sys.stderr)
        return 1
    text = out.stdout
    # llama.cpp writes timings to stderr; strip any leaked prompt echo and log noise from stdout
    if text.startswith(prompt):
        text = text[len(prompt):]
    text = re.sub(r"^(llama_|load_|print_info|main:).*$", "", text, flags=re.MULTILINE)
    text = text.strip()
    if not text:
        print("RESPONDER_ERROR: empty content from the local model", file=sys.stderr)
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
