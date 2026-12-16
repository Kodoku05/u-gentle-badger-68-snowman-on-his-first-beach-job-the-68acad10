"""Deliver the storybook snowman ice-cream seller's first beach shift.

His brave grin holds steady while meltwater gathers around his red boots.
"""

import os
import shutil


def main():
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"Wrote {destination} ({os.path.getsize(destination)} bytes)")


if __name__ == "__main__":
    main()
