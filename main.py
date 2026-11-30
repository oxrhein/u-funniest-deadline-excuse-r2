#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line (at most 120 characters) to the kit output folder:
the funniest excuse a human gives for missing a deadline.

The excuse is a single sentence spoken by the person themselves:
a neighbour's parrot, a password, and a very specific time — a concrete
human detail with a surprise twist, in the voice of someone actually
saying it out loud.
"""

import os

EXCUSE = "My neighbour's parrot learned my password and locked me out of the drive at 11:58."


def main() -> None:
    # The grader mounts its output folder here; locally the kit check
    # points MAKEFUN_OUTPUT_DIR at the kit output folder instead.
    # Never delete or clear this folder: on the grader it is a mount
    # point, and removing it breaks the run.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # The gate requires 1 to 120 UTF-8 characters, not only whitespace.
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 120, f"excuse is {len(text)} chars, must be 1-120"

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"Wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
