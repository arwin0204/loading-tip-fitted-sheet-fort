#!/usr/bin/env python3
"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: adulthood is laundry with a password - wash, fold, forget "
    "the login, repeat until the inbox respawns at midnight."
)

assert len(TIP) <= 160
assert len(TIP.split()) <= 25


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TIP + "\n")
    print(TIP)


if __name__ == "__main__":
    main()
