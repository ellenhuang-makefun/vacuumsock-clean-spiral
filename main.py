"""Wordless standoff: robot vacuum vs one stubborn sock.

Writes the entry picture to /output/entry.png.
The picture: the vacuum has cleaned a spiral trail around the sock,
which stands untouched in the dusty centre, toe pointed, brush hovering.
"""
import os
import shutil
import sys


def source_image():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    out_dir = "/output"
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source_image(), dest)
    size = os.path.getsize(dest)
    if size <= 0 or size > 1048576:
        raise SystemExit("entry.png outside gate size")
    print(dest, size)


if __name__ == "__main__":
    main()
