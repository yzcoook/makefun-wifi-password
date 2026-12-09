#!/usr/bin/env python3
"""Write one line -- a joke about Wi-Fi passwords -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "Our Wi-Fi password is 'incorrect', so every guest who mistypes it gets a polite confirmation from the router: yes, that is incorrect."

# The gate requires one line of 1-140 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 140, "entry line must be a single line of 1-140 characters"
assert LINE == LINE.strip(), "entry line must not have leading or trailing whitespace"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
