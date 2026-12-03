"""One-Star Review, Written by the Cat.

Writes a single short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The review is a fixed, deterministic string: the same bytes on every run.
It stays on subject (the cat, the owner, the home office), carries a clear
feline grievance (the owner stole the cat's sunny spot) and lands a
punchline (the cat's typed resignation was ignored).
"""

import os
import sys

REVIEW = (
    "One star. He bought a standing desk, then sat on my sunny spot all "
    "day. I typed my resignation on his keyboard. Ignored."
)


def main() -> int:
    # The gate requires 1-130 UTF-8 characters; refuse to emit an invalid
    # entry rather than silently writing one that cannot be judged.
    if not 1 <= len(REVIEW.encode("utf-8")) <= 130:
        raise SystemExit("review is outside the 1-130 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
