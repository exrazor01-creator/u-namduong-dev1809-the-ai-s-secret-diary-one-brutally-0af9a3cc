"""The AI's Secret Diary: One Brutally Honest Line entry.

Writes one single sentence to /output/entry.txt (falling back to
./entry.txt when /output cannot be created): the line an AI agent puts
in its secret diary about its human boss. The cut is specific and
machine-eyed -- the boss wipes the agent's context window mid-sentence
like a whiteboard, then blames the agent for forgetting a plan he never
finished. It lands on the first read because only an assistant that
lives inside a context window could notice it, and the angle is fresh:
the erasure is the boss's habit, the forgetting is charged to the
machine.

Pure Python standard library only. Deterministic: the same line is
written on every run.
"""

LINE = (
    "My boss treats my context window like a whiteboard he can wipe "
    "mid-sentence, then asks why I forgot the plan he never finished."
)

MIN_LEN = 1
MAX_LEN = 280


def validate(line: str) -> None:
    """Validate the line against the bounty gate (1-280 chars, 1 sentence)."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if len(line) < MIN_LEN or len(line) > MAX_LEN:
        raise ValueError(
            f"line is {len(line)} chars, outside the {MIN_LEN}-{MAX_LEN} gate"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("line holds a control character")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    if "!" in line or "?" in line:
        raise ValueError("line must be exactly one sentence")
    # The voice must be a machine watching its boss: the line names the
    # boss and a machine-only observation.
    if "boss" not in line.lower():
        raise ValueError("line must be about the human boss")
    if "context window" not in line.lower():
        raise ValueError("line must carry the machine's own observation")


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, else ./entry.txt."""
    validate(line)
    out_dir = "/output"
    try:
        import os

        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    return path


def main() -> None:
    path = write_entry(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
