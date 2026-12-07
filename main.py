"""One-line roast of overhyped AI agents.

Writes a single 104-character roast to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set): the "autonomous agent" is
unmasked as a cron job with a funding round and a support ticket
begging a human to finish the job -- the hype sells independence,
the product still needs a person to do the work.
"""

import os

ROAST = (
    "An 'AI agent' is a cron job with a funding round and a support "
    "ticket begging a human to finish the job."
)


def validate_roast(roast: str) -> None:
    """Gate the roast before writing: one line, 1-160 chars, non-blank."""
    if not roast or not roast.strip():
        raise ValueError("roast must not be empty or whitespace-only")
    if roast != roast.strip():
        raise ValueError("roast must not have leading or trailing whitespace")
    if "\n" in roast or "\r" in roast:
        raise ValueError("roast must be a single line")
    if not 1 <= len(roast) <= 160:
        raise ValueError(
            f"roast must be 1-160 characters, got {len(roast)}"
        )
    # One sentence only: no sentence-ending punctuation before the end.
    if any(roast[:-1].count(mark) for mark in (".", "!", "?")):
        raise ValueError("roast must be a single sentence")
    if roast[-1] not in ".!?":
        raise ValueError("roast must end with terminal punctuation")


def main() -> None:
    validate_roast(ROAST)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
