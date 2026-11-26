#!/usr/bin/env python3
"""Write one job title to the output target.

Deterministic: no network, no clock, no randomness. The title is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, and enforces the
competition gate: 1 to 60 characters, not only white space.
"""

import os
import sys
from pathlib import Path

TITLE = "Senior Chicken Sexer, Free Range Division"

MIN_CHARS = 1
MAX_CHARS = 60
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path(argv, env) -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if argv:
        return Path(argv[0])
    env_path = env.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def check_title(text: str) -> int:
    """Enforce the competition gate: 1 to 60 chars, not only white space.

    Returns the character count. Raises ValueError when the gate fails.
    """
    chars = len(text)
    if chars < MIN_CHARS or chars > MAX_CHARS:
        raise ValueError(f"job title is {chars} characters, outside 1-60")
    if not text.strip():
        raise ValueError("job title is only white space")
    return chars


def write_entry(path: Path, text: str) -> int:
    """Validate the title and write it to path, making parents as needed."""
    chars = check_title(text)
    if not path.parent.exists():
        path.parent.mkdir(parents=True)
    path.write_text(text, encoding="utf-8")
    return chars


def main(argv=None, env=None) -> int:
    """Write the title and exit 0; exit 1 if the gate fails."""
    path = resolve_output_path(
        list(sys.argv[1:] if argv is None else argv),
        dict(os.environ if env is None else env),
    )
    try:
        chars = write_entry(path, TITLE)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    print(f"wrote {chars} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
