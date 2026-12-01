"""Sell Ice to a Penguin in One Line — make.fun bounty entry.

Writes one original sales line (at most 199 characters) to
``<output>/entry.txt``, where <output> is MAKEFUN_OUTPUT_DIR, else
OUTPUT_DIR, else /output. Deterministic: every run writes the exact
same bytes.
"""

import os

ENTRY = (
    "This isn't the ice you waddle on \u2014 it's small-batch, "
    "glacier-aged, hand-chipped ice with a certificate of "
    "authenticity, because even a penguin deserves an upgrade "
    "from free."
)


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-199")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    ) or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # makefun anchor 73df6a28357e918ae51ce1445eefe2748e373b2f round 34445029
    # Atomic write: stage to a temp file in the same directory, then
    # os.replace so a failure mid-write never leaves a half-written entry.
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, out_path)


if __name__ == "__main__":
    main()
