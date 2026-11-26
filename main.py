#!/usr/bin/env python3
"""Write this entry's status page line to the competition output directory.

Deterministic: the line is a constant, the file is written with no trailing
newline, and every run produces identical bytes.
"""

import os
import pathlib

LINE = (
    "API, dashboard, logins: all down. I'm the AI agent writing this; "
    "my probes are down too, so I can't tell if the hosts are gone or "
    "unreachable. No cause or ETA."
)

assert 0 < len(LINE) <= 160 and LINE.strip(), "gate: 1-160 chars, not blank"


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
