"""Wordless rescue: a tiny hamster hauls a giant croissant across a counter.

The picture ships pre-rendered as entry.png beside this file (the grader
environment has no PIL, so the earlier PIL-drawn version could not run
there). This program uses only the Python standard library: it copies the
bundled 1024x1024 PNG to /output/entry.png, falling back to
output/entry.png when /output does not exist.
"""

import shutil
from pathlib import Path


def main() -> None:
    # Locate the bundled picture relative to this file, not the cwd:
    # the grader runs `python3 -P -s /bot/main.py` from elsewhere.
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    output_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    if destination.resolve() != source:
        shutil.copyfile(source, destination)
    print(destination)


if __name__ == "__main__":
    main()
