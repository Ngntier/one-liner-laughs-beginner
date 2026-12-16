"""One-liner laughs entry: emit a single short joke line."""

import os

# The joke is kept as one plain sentence so the gate sees exactly
# one line of UTF-8 text, comfortably inside the character limit.
JOKE = (
    "I bought a planner to get organized, and now I have a "
    "beautifully scheduled record of everything I confidently didn't do."
)


def output_path():
    """Resolve where entry.txt belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_gate(text):
    """Fail loudly rather than emit something outside the gate."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length outside 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on a single line")
    return text


def main():
    check_gate(JOKE)
    target = output_path()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
