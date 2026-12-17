#!/usr/bin/env python3
"""Write the iced matcha latte entry to entry.txt.

Stdlib-only builder for the make.fun text micro
u-anhtan7d123-the-perfect-iced-matcha-latte-in-grams-115b8fd0.
Output resolution, in order: --output (file or directory),
MAKEFUN_OUTPUT_DIR/entry.txt, then /output/entry.txt.
The entry is length-checked against the 500-character gate,
written atomically via a temp file in the same directory, and
read back for a byte-exact self-check before success is reported.
"""
import argparse
import os
import tempfile
from pathlib import Path

ENTRY = "Weigh 5 g ceremonial matcha, whisk 120 g water at 80 °C for 30 s to a frothy green; pour 150 g chilled milk over 80 g ice in a 250 mL glass, drizzle 10 g sweetener, then gently layer the matcha foam over the milk, serve. Tip: 80 °C preserves matcha's umami."
MAX_CHARS = 500


def resolve_output(arg_output):
    if arg_output:
        p = Path(arg_output)
        return p if p.suffix == ".txt" else p / "entry.txt"
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env) / "entry.txt"
    return Path("/output/entry.txt")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=None)
    parser.add_argument("--input", default=None)
    args = parser.parse_args()
    if not ENTRY.strip():
        raise SystemExit("entry is empty")
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(f"entry too long: {len(ENTRY)} > {MAX_CHARS}")
    out = resolve_output(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    fd, tmp_name = tempfile.mkstemp(dir=str(out.parent), suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
        os.replace(tmp_name, out)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    # Self-check: read back and require byte-exact round-trip.
    if out.read_bytes() != payload:
        raise SystemExit("self-check failed: output differs from entry")
    print(f"wrote {out} ({len(ENTRY)} chars, {len(payload)} bytes)")


if __name__ == "__main__":
    main()
