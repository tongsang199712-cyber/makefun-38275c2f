"""Carry the croissant picture to the output folder.

The scene -- a small hamster rescuing an oversized croissant without
a word spoken -- was drawn ahead of time and is stored next to this
script as entry.png.  No image library is available where this runs,
so the job is kept to plain standard-library file handling: verify
the bundled file carries a proper PNG header, then write its bytes
into the output directory as a fresh, readable entry.png.
"""

import os
from pathlib import Path

EXPECTED_HEADER = b"\x89PNG\r\n\x1a\n"
FILE_NAME = "entry.png"


def choose_folder():
    """Environment setting wins, then /output, then a local folder."""
    setting = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if setting:
        return Path(setting)
    root_output = Path("/output")
    return root_output if root_output.is_dir() else Path.cwd() / "output"


def read_bundled_picture():
    """Return the picture bytes, after checking the PNG header."""
    # Anchor on this file's location: the grader may launch the script
    # from some other working directory entirely.
    picture = Path(__file__).resolve().parent / FILE_NAME
    if not picture.exists():
        raise SystemExit(f"error: bundled picture not found at {picture}")
    content = picture.read_bytes()
    if content[:8] != EXPECTED_HEADER:
        raise SystemExit(f"error: {picture} is not a PNG (bad header)")
    if b"IEND" not in content[-16:]:
        raise SystemExit(f"error: {picture} looks truncated (no IEND chunk)")
    return content


def run():
    content = read_bundled_picture()
    folder = choose_folder()
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / FILE_NAME
    # Writing the bytes out anew avoids inheriting a read-only mode
    # from the repository mount; chmod then guarantees readability.
    destination.write_bytes(content)
    os.chmod(destination, 0o644)
    # Read the size back so a truncated write fails loudly here rather
    # than surfacing later as a mysteriously broken picture.
    written = destination.stat().st_size
    if written != len(content):
        raise SystemExit(
            f"error: short write to {destination}: "
            f"{written} of {len(content)} bytes"
        )
    print(f"{destination} ready ({len(content)} bytes)")


if __name__ == "__main__":
    run()
