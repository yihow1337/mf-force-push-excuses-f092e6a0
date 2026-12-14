#!/usr/bin/env python3
"""Write the competition artifact: one deadpan force-push excuse.

Single line, no trailing newline, byte-identical on every run.
"""

import os
import pathlib

EXCUSE = (
    "I force-pushed main at 16:58 on a Friday. I have no fear response, "
    "no on-call rotation, and no idea why everyone just stood up in unison."
)


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
