#!/usr/bin/env python3
"""Write the one image prompt that always works to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Golden hour, 85mm, subject left third holding a chipped enamel mug, "
    "gaze past camera, window light\n"
    "Forced detail: chipped enamel mug"
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    fallback = Path("/output")
    try:
        fallback.mkdir(parents=True, exist_ok=True)
        if os.access(fallback, os.W_OK):
            return fallback
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def validate(entry: str) -> None:
    lines = entry.split("\n")
    assert len(entry) <= 140, f"entry too long: {len(entry)} chars"
    assert len(lines) == 2, f"entry must be exactly two lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "entry lines must not be blank"
    assert lines[1].startswith("Forced detail: "), "second line must name the forced detail"


def main() -> None:
    validate(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
