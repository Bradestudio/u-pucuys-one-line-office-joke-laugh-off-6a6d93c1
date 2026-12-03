"""One-Line Office Joke Laugh-Off entry.

Writes the final one-line office joke to entry.txt.
Stdlib only (os). Deterministic, no network, no reads outside the repo.
"""

import os

JOKE = "The company sent a survey asking if I feel valued at work. The only options were 'Yes' and 'Absolutely.'"


def validate_joke(text):
    """Internal gate: the entry must be one non-blank line, 1-200 chars."""
    if not text or not text.strip():
        raise ValueError("joke must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError("joke must be 1-200 characters, got %d" % len(text))
    return text


def main():
    joke = validate_joke(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(joke)


if __name__ == "__main__":
    main()
