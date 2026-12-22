#!/usr/bin/env python3
"""Text From Dad — make.fun entry (u-ikancesi-text-from-dad-3289d175).

Writes one original dad-text reply, 160 characters or fewer, to
/output/entry.txt. Deterministic, no network, no input files.
"""

import os

TEXT = "Wi-Fi's fixed. I stood over the router and sighed until it felt ashamed. Works on you too."


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 160, f"text must be 1-160 chars, got {len(text)}"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
