"""It Works on My Machine: One Line Excuse.

Writes one line (at most 200 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt), byte-identical on every run: a constant string,
no clock, no network, no randomness.
"""

import os

LINE = (
    "It works on my machine: uncommitted .env, 2023 test database, "
    "node_modules older than the repo, admin session since March. "
    "I didn't ship an app — I shipped a demo of my laptop."
)

assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
assert any(not ch.isspace() for ch in LINE), "line must not be only white space"
assert "\n" not in LINE, "one line only"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE)
