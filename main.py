"""Text From Dad — entry program.

Writes one dad-text reply to /output/entry.txt.

The reply is assembled from parts so the line stays exactly as written:
a short status update, then the dad's deadpan explanation, then the
punchline that turns the same trick back on the kid.
"""

import os


def build_reply() -> str:
    """Return the single dad-text line for this entry."""
    status = "Wi-Fi's fixed."
    method = "I stood over the router and sighed until it felt ashamed."
    punchline = "Works on you too."
    return " ".join([status, method, punchline])


def validate(text: str) -> str:
    """Check the reply against the gate: one line, 1-160 chars, UTF-8.

    Returns the text unchanged so the caller can write it as-is.
    """
    if not text or text != text.strip():
        raise SystemExit("reply must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("reply must be a single line")
    if len(text) > 160:
        raise SystemExit("reply is longer than 160 characters")
    text.encode("utf-8")  # fail loudly here rather than at write time
    return text


def main() -> None:
    text = validate(build_reply())

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
