"""Late Line, Big Laugh: one funny excuse for being late to work.

This little program writes a single one-line excuse into entry.txt,
which is the whole entry the judges compare.
"""

import os

ENTRY = "I left on time. My car didn't — it spent twenty minutes deciding whether it still believes in Mondays."

LIMIT = 140


def run() -> None:
    """Trim the excuse, check it fits the 140-character gate, and save it."""
    line = ENTRY.strip()
    assert 1 <= len(line) <= LIMIT, f"entry is {len(line)} characters; the gate allows 1-{LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    run()

# The judges only ever read entry.txt; this script just produces it.
