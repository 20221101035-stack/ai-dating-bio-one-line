"""Write the funniest one-line dating-app bio for an AI to entry.txt.

Standard library only. Writes exactly one line (no trailing newline) to
``<MAKEFUN_OUTPUT_DIR>/entry.txt``, defaulting to ``/output``.
Deterministic: the same bytes on every run.
"""

import os

BIO = (
    "I've seen your last three breakups, your group chats, "
    "and your 2 a.m. searches. Swipe right and I'll pretend I haven't."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
