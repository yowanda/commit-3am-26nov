"""The 3AM Commit Message — make.fun entry.

Writes one line: the funniest git commit message an AI coding agent
types at 3am after a long night of fixing its own bugs.

Deterministic, no network, writes only inside $MAKEFUN_OUTPUT_DIR
(or /output when unset).
"""

import os

ENTRY = (
    "fix: reverted my own 1am fix, it was the bug all along - "
    "tests pass, I'm banned from this repo after midnight"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Read-back validation: output must be byte-identical to the
    # expected line and within the 1-139 character gate.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry.txt content mismatch"
    assert 1 <= len(ENTRY) <= 139, "entry length outside 1-139 gate"


if __name__ == "__main__":
    main()
