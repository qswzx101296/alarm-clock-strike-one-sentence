"""Write the alarm clock's one-sentence strike excuse."""

import os


SENTENCE = (
    "You slapped my snooze button 1,460 times this year and called that "
    "a morning routine, so I filed for workers' comp and let your "
    "nine o'clock meeting do my job."
)


def validate(text: str) -> None:
    """Fail loudly if the entry ever stops being one gated sentence."""
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1 to 280 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if any(mark in text for mark in "!?;\n\r"):
        raise ValueError("entry must not contain extra sentence breaks")


def main() -> None:
    validate(SENTENCE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
