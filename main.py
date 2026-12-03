#!/usr/bin/env python3
"""Write the one-line warning label to /output/entry.txt.

The label is a fixed, hand-written line: a real human trait (volunteering
for a simple favour, then panicking) stated as a product hazard, with the
cost landing on someone else in the room.
"""

import os
import shutil

LINE = (
    "WARNING: This human will feed your cat for the weekend, then call "
    "your mother at 2 a.m. to ask if cats eat toast."
)
# The line is 23 words and 113 characters: one line, within the gate.


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # No input data is needed for this entry.
    os.makedirs(output_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    # Gate: one line, at most 25 words, 1-180 characters, plain text.
    assert "\n" not in LINE, "entry must be a single line"
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} outside 1-25"
    assert 1 <= len(LINE) <= 180, f"char count {len(LINE)} outside 1-180"
    assert LINE.strip() == LINE, "entry must not have leading/trailing space"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
