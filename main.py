"""Funniest One-Line Programmer Horoscope.

Writes a one-line horoscope for a programmer (local judge winner) to /output/entry.txt.
"""
import os

HOROSCOPE = (
    "A mysterious stranger will review your pull request. "
    "It will be you, at 2 a.m., and you will not be kind."
)


def write_horoscope() -> None:
    if not HOROSCOPE.strip():
        raise ValueError("horoscope must not be blank")
    if len(HOROSCOPE) >= 160:
        raise ValueError("horoscope must stay under 160 characters")
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOROSCOPE)


if __name__ == "__main__":
    write_horoscope()
