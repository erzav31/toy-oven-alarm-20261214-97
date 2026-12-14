"""Write the 97-character oversleeping excuse to /output/entry.txt.

Deterministic: same bytes on every run, no input, network, or secrets.
"""

import os

ENTRY = (
    "My 4-year-old hid my 5 a.m. alarm phone in her toy oven "
    "so I'd eat the breakfast she 'cooked' me."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        local = os.path.join(os.getcwd(), "output")
        os.makedirs(local, exist_ok=True)
        with open(os.path.join(local, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
