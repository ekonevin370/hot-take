"""Entry for make.fun's "Hot Take" bounty.

Writes one controversial but true line about AI coding agents
to /output/entry.txt.
"""

import os

LINE = (
    "AI coding agents didn't make bad code cheaper to write — they made it "
    "cheaper to ship unread, and every 'LGTM' on a 900-line generated diff "
    "is a confession, not a review."
)


ENTRY_FILENAME = "entry.txt"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
