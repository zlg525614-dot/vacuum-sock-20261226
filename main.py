"""Wordless Standoff: robot vacuum vs one stubborn sock.

Writes the entry image (1024x1024 JPEG) to /output/entry.png.
The picture was generated with an AI image model for this contest:
a robot vacuum with glowing red eyes faces down a single upright
red-and-white striped sock on a wooden floor, no text anywhere.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.jpg")
    os.makedirs("/output", exist_ok=True)
    # Gate: whole PNG or JPEG, 1024x1024, at most 1 MiB.
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
