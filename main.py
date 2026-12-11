#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes exactly one line to /output/entry.txt: an honest, checkable
prediction about Bitcoin and AI agents in 2027.
Deterministic: the same line on every run. No network, no input,
no secrets, nothing read outside this repository.
"""

import os

# A bold, checkable call with a specific price threshold and a specific
# claim about who places the trades, hedged only by the joke about the
# skeptics — specific enough that the end of 2027 can prove it wrong.
LINE = (
    "By the end of 2027, Bitcoin closes above $150,000, AI agents place "
    "most crypto trades, and the loudest skeptics will swear they "
    "predicted both."
)


def _validate(text: str) -> None:
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line must be 1-200 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text.strip():
        raise ValueError("line must not be only whitespace")


def _write_atomic(path: str, text: str) -> None:
    """Write text to path atomically: temp file, fsync, chmod, rename.

    A reader never sees a half-written entry.txt, and a crash mid-write
    leaves the previous complete file in place.
    """
    tmp_path = path + ".tmp"
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


def main() -> None:
    _validate(LINE)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    _write_atomic(path, LINE)

    # Verify what landed on disk is exactly the line, byte for byte.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise RuntimeError("entry.txt does not match the intended line")


if __name__ == "__main__":
    main()
