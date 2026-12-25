"""Funniest One-Line World Prediction for 2030.

Three ORIGINAL candidate lines drafted in-session:
1. In 2030, your fridge will order oat milk, your doorbell will gossip
   with the neighbour's, and you'll still stand in the kitchen asking
   why you came in.
2. In 2030, your family group chat will have 4 humans, 14 AI
   assistants, and one uncle forwarding daily warnings about the
   other 17 before breakfast. (sharpened in revision: tighter verbs,
   "daily" makes the forwarding a routine, not an event)
3. In 2030, every toddler will have a sleep score, a screen-time
   lawyer, and a grandparent who still says, "In my day we just napped."

Choice: #2. It is the most eerily plausible: family chats already fill
with bots, summaries and forwarded warnings, so 14 assistants among
4 humans is a small step, not science fiction. The arithmetic is the
twist -- the uncle warns about "the other 17" (3 humans + 14
assistants), quietly counting the machines as family members worth
warning about, and "before breakfast" keeps it in everyday life.
"""

import os

ENTRY = (
    "In 2030, your family group chat will have 4 humans, 14 AI "
    "assistants, and one uncle forwarding daily warnings about the "
    "other 17 before breakfast."
)

MAX_CHARS = 180


def validate(line: str) -> str:
    """Return the line if it fits the gate: one line, 1-180 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def output_path() -> str:
    """Where the harness reads the entry: $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        return os.path.join(out_dir, "entry.txt")
    except OSError:
        return "entry.txt"


def main() -> None:
    line = validate(ENTRY)
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
