"""It Works on My Machine: One Line Excuse.

Prints exactly one line to /output/entry.txt: the excuse that comes
right after "it works on my machine" when it clearly does not work
anywhere else.
"""

import os

LINE = (
    "It works on my machine -- the laptop where the cache has been warm "
    "since Tuesday, the timezone flipped at midnight, and the CEO only "
    "ever watches the one screen that still works."
)

# The gate requires 1..200 characters, not only whitespace. Fail loudly
# instead of silently shipping a too-long line.
assert 1 <= len(LINE) <= 200, "entry line must be 1..200 chars, got %d" % len(LINE)
assert LINE.strip(), "entry line must not be only whitespace"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "./output" if os.path.isdir("./output") else "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
