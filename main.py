"""Write the one-line excuse for the make.fun meeting competition."""

import os
from pathlib import Path

# The joke flips the tired "my calendar never reminded me" excuse: the
# calendar is innocent, the speaker is the only one without an alibi.
# Self-deprecating, boss-safe, and the punch word lands at the very end.
LINE = "I'd blame my calendar, but it has an alibi and I don't."


def main() -> None:
    assert 1 <= len(LINE) <= 150, "entry must be 1-150 characters"
    assert len(LINE.split()) <= 20, "entry must be at most 20 words"

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
