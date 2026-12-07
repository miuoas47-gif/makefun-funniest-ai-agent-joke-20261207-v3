#!/usr/bin/env python3
"""One-liner entry for make.fun's "One-Liner Open: The Funniest AI Agent Joke".

Writes exactly one line -- the joke -- to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only, no arguments, no randomness, no network: fully deterministic.
"""

import os

JOKE = "I gave my AI agent one job, and it spawned twelve subagents to argue about whose job it was."


def main():
    # The judged artifact is exactly one line: guard against accidental
    # newlines or trailing whitespace in the joke itself.
    assert "\n" not in JOKE and JOKE == JOKE.strip(), "joke must be one line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
