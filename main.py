"""It Was Already Like That — Sofa Fluff Denial picture entry.

The cartoon ships in this repository as sofa-fluff.png. Running this
program copies that picture, byte for byte, into the output folder
the grader provides, under the name the competition asks for.
"""

import os
from pathlib import Path

SOURCE_NAME = "sofa-fluff.png"
OUTPUT_NAME = "entry.png"


def picture_bytes() -> bytes:
    data = (Path(__file__).resolve().parent / SOURCE_NAME).read_bytes()
    # Refuse to hand the grader anything that is not really a PNG:
    # every PNG stream opens with this fixed eight-byte signature.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{SOURCE_NAME} does not start with a PNG signature")
    return data


def main() -> None:
    target = os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), OUTPUT_NAME
    )
    with open(target, "wb") as handle:
        handle.write(picture_bytes())


if __name__ == "__main__":
    main()
