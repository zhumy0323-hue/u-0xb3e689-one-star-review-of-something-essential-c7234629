"""One-star review of something essential.

Writes a single deadpan one-star review to /output/entry.txt.
Standard library only, no network, no randomness: two runs produce
identical bytes.
"""

import os

REVIEW = (
    "One star. Oxygen has no flavor, no unsubscribe button, and I am "
    "forced to use it every second of every day. Honestly, I cannot "
    "live without it."
)


def main() -> None:
    # The text is a fixed constant, so the output is fully deterministic.
    assert 1 <= len(REVIEW) <= 160, "review must be 1-160 characters"
    assert "\n" not in REVIEW and "\r" not in REVIEW, "review must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
