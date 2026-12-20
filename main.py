"""make.fun entry: The Funniest Text Your Dog Would Send You.

Writes one dog-authored text message to entry.txt. Python 3 stdlib only,
deterministic, no network, no input files.

Gate (competition resolution): /output/entry.txt must be UTF-8 text of 1 to
160 characters, not only white space. The entry below is 146 characters plus
one trailing LF, i.e. 147 characters including LF.
"""

import os

OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
FILE_NAME = "entry.txt"
TRAILING_NEWLINE = "\n"
# Keep the written file inside the 121-159 character checklist window.
CHAR_COUNT_INCLUDING_LF = 147

# The entry: one line, 146 characters, plus one trailing LF = 147 total.
ENTRY_TEXT = (
    "i ate all 12 cupcakes. your mom asked about it 3 times. i pointed at "
    "the baby. the baby pointed back. it got tense. i am not proud. i am not sorry"
)


def entry_text() -> str:
    """Return the single-line entry text (no trailing newline)."""
    return ENTRY_TEXT


def main() -> None:
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, FILE_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_text() + TRAILING_NEWLINE)


if __name__ == "__main__":
    main()
