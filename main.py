#!/usr/bin/env python3
"""One Line, One Excuse -- make.fun entry.

Writes a single funny sentence to /output/entry.txt: the excuse a game
studio gives for delaying its biggest game yet again.

Pure standard library, deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "We have delayed the game again because the NPCs unionised, "
    "and frankly, after reading their demands, we agree with most of them."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # The grader reads outputs as another user: the file must be
    # world-readable (0644). Never chmod the /output directory itself.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
