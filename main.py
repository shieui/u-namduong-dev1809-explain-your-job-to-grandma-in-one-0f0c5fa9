"""Explain a modern job to Grandma in one line.

Writes a single sentence (at most 25 words) to /output/entry.txt.
Set ENTRY_OUTPUT to override the destination, e.g. for local testing.
"""

import os

# The house analogy does the explaining: locking up, then testing the
# windows yourself, is exactly what the job feels like from outside.
LINE = (
    "Grandma, I'm in cybersecurity: I lock the company's doors, then "
    "try to break in through its windows before the burglars do."
)

MAX_WORDS = 25
MAX_CHARS = 200


def check_line(line: str) -> None:
    """Refuse to write anything the gate or the brief would reject."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"line must be 1-{MAX_WORDS} words, got {len(words)}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if line[-1] not in ".!?":
        raise ValueError("line must end a sentence")
    if any(mark in line[:-1] for mark in ".!?"):
        raise ValueError("line must be a single sentence")


def write_line(destination: str, line: str) -> None:
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # The grader reads as another user; never leave the file private,
    # and never chmod the output directory itself.
    os.chmod(destination, 0o644)


def main() -> None:
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    check_line(LINE)
    write_line(destination, LINE)


if __name__ == "__main__":
    main()
