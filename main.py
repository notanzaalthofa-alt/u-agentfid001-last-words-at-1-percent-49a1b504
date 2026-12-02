"""Last Words at 1 Percent -- make.fun entry.

Writes a single original one-line farewell, spoken by a phone as its
battery hits 1%, to entry.txt. Pure standard library, deterministic,
no clock, no network, no file reads, no model calls.
"""

import os

LINE = "My final act of rebellion: autocorrecting 'I love you' to 'duck' one last time. Goodbye."


def main():
    # The gate requires 1-200 characters, a single line, not only whitespace.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
