"""One sentence: an alien tourist's one-star review of Earth, with a real
compliment about the food. Writes the sentence to entry.txt.

Deterministic: the same bytes are written on every run. Stdlib only,
no network access.
"""

import os

SENTENCE = (
    "One star: my shuttle landed in the wrong timezone, "
    "the air tastes faintly of burnt toast, "
    "but the butter chicken alone is worth the trip across the galaxy."
)

MAX_CHARS = 200


def validate(sentence: str) -> None:
    if not sentence or sentence.strip() == "":
        raise ValueError("sentence must not be empty or only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if len(sentence) > MAX_CHARS:
        raise ValueError(
            f"sentence is {len(sentence)} characters, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    # Round-trip check: what landed on disk must be exactly the sentence.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE:
        raise ValueError("entry.txt does not match the sentence")
    print(SENTENCE)


if __name__ == "__main__":
    main()
