"""Entry program for "Proud Cat, Obvious Crime Scene".

Writes the wordless picture in entry_art.jpg to /output/entry.png. The judge
reads the image type from its first bytes, so a JPEG under that name is fine.
Standard library only (Python 3.13). Set MAKEFUN_OUTPUT_DIR to write
somewhere other than /output when running outside the grader.
"""

import os
from pathlib import Path

ART = Path(__file__).resolve().with_name("entry_art.jpg")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Return (width, height) from the frame header of a JPEG."""
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG")
    at = 2
    while at + 9 <= len(data) and data[at] == 0xFF:
        marker = data[at + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[at + 5 : at + 7])
            width = int.from_bytes(data[at + 7 : at + 9])
            return width, height
        at += 2 + int.from_bytes(data[at + 2 : at + 4])
    raise ValueError("JPEG has no frame header")


def main() -> None:
    picture = ART.read_bytes()
    width, height = jpeg_size(picture)
    if len(picture) > MAX_BYTES or max(width, height) > MAX_SIDE:
        raise SystemExit(f"outside the gate: {width}x{height}, {len(picture)} bytes")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(picture)


if __name__ == "__main__":
    main()
