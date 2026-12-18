"""One Line: The Worst Advice You Ever Actually Followed.

The entry is a single English line, at most 140 characters, about a piece
of genuinely bad advice that the narrator actually followed -- and the
permanent evidence it left behind. A barber's confident claim that a
mullet is "timeless" collides with wedding photos that now read as a
"before" picture: the advice, the act of following it, and the lasting
damage all land inside one sentence.

Running this module validates the line and writes it, followed by a
single trailing newline, to /output/entry.txt. The output is fully
deterministic: the same line is produced on every run.
"""

from pathlib import Path

# The chosen one-liner, assembled from concatenated fragments so the
# source stays readable while the rendered entry is exactly one line.
LINE = (
    "My barber said, 'Trust me, a mullet is timeless,' "
    "so my wedding photos look like a 'before' picture from 1987."
)

MAX_LENGTH = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Return ``line`` unchanged if it satisfies the entry rules.

    Rules: the line must be a string of 1 to 140 characters and must not
    contain a newline character anywhere inside it. Any violation raises
    ValueError with a message naming the broken rule.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line without newlines")
    return line


def render() -> str:
    """Return the validated entry text, ready to be written to disk."""
    return validate(LINE) + "\n"


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the entry to ``path``, creating parent directories first.

    Only the file itself is created or overwritten; the output directory
    is never removed and its permissions are never changed.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(), encoding="utf-8")
    return path


def main() -> None:
    """Validate the line and write it to /output/entry.txt."""
    write_entry()


if __name__ == "__main__":
    main()
