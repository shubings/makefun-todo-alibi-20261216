"""The 2024 TODO Alibi entry: one line, written deterministically.

Writes the entry to entry.txt inside $MAKEFUN_OUTPUT_DIR when set,
otherwise /output/entry.txt, falling back to ./entry.txt.
Stdlib only, no randomness, no network.
"""

import os
from pathlib import Path

# The alibi: a TODO that outlived four model upgrades must surely
# have been promoted to architecture by now. Deadpan, one sentence.
ENTRY_LINE = (
    "In my defence, that 2024 TODO has survived four model "
    "upgrades, so I assumed it had been promoted to architecture."
)


def candidate_paths():
    """Yield output locations in order of preference."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        yield Path(configured) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("./entry.txt")


def main() -> None:
    payload = ENTRY_LINE + "\n"
    last_error = None
    for target in candidate_paths():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(payload, encoding="utf-8")
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt anywhere") from last_error


if __name__ == "__main__":
    main()
