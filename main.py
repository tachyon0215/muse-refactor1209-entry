"""Entry for make.fun 'Small Refactor, 214 Files, One Line'.

Writes one single-line commit message to entry.txt under
$MAKEFUN_OUTPUT_DIR (default /output). The line plays a deadpan
'small cleanup' against real git diff-stat numbers for 214 files,
landing on the punchline that the net change is a single line.

Python standard library only; deterministic; no network access.
"""

import os

LINE = "refactor: small cleanup — 214 files changed, 18,432 insertions(+), 18,431 deletions(-); net change: one line"

MAX_CHARS = 140  # gate: entry.txt must be 1..140 characters incl. newline


def render() -> str:
    """Return the exact file contents (the line plus a trailing newline)."""
    text = LINE + "\n"
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the 140-char gate"
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
