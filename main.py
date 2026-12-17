"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one short cold brew concentrate recipe for a home brewer with
a kitchen scale, a jar and a filter: exact grams of coffee and water,
a grind cue, a steep time, a dilution ratio and one pro secret that
keeps the cup free of bitterness. The gate wants UTF-8 text of 1 to
180 characters in /output/entry.txt.
"""

import os
import sys

LINE = (
    "Stir 100g coarse coffee (sea-salt grind) into 700g cold water "
    "(1:7); steep 16h in fridge, filter gently, dilute 1:2. Secret: "
    "never squeeze grounds - that releases bitterness."
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1 to 180 characters, one line."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-180")
    text.encode("utf-8")
    return True


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return os.path.join(fallback, "entry.txt")


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
