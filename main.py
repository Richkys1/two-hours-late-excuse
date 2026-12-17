"""Write one excuse text to the boss after waking up two hours late."""

import os

TEXT = (
    "Sorry boss, I woke at six, sat down 'for one minute' to pick socks, "
    "and time-traveled to eight. One sock on. ETA 20."
)


def check(text: str) -> str:
    """Gate guard: 1-180 UTF-8 chars, not blank, at most 25 words."""
    assert 1 <= len(text) <= 180, f"text is {len(text)} chars, cap is 180"
    assert text.strip(), "text must not be blank"
    assert len(text.split()) <= 25, f"text is {len(text.split())} words, cap is 25"
    text.encode("utf-8")
    return text


def main() -> None:
    text = check(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)}-char, {len(text.split())}-word text to entry.txt")


if __name__ == "__main__":
    main()
