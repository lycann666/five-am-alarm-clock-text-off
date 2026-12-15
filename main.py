"""Write the 5 A.M. alarm clock text to /output/entry.txt.

Why this line: the judge rewards a fresh, surprising idea in the voice of a
cheerful, faintly smug appliance, and penalises familiar snooze-button
material. So the clock has been gossiping with the coffee machine and has
already told it the owner is a morning person; now the owner has to perform
or embarrass them both. The scene, the claim, and the plea all land on the
first read, and the punch ("don't embarrass us") sits on the last words,
with clock and owner as accomplices rather than opponents.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only whitespace; the task asks for one short line ending
with a period. validate() enforces all of that before anything is written,
so a future edit to LINE that breaks the gate fails loudly instead of
silently producing an invalid entry.
"""

import os

LINE = (
    "Good morning, I told the coffee machine you're a morning person, "
    "so please don't embarrass us."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140
# The gate measures the whole file, and main() appends one newline, so the
# line itself may use at most MAX_CHARS - 1 characters.
MAX_LINE_CHARS = MAX_CHARS - 1


def validate(line: str) -> str:
    """Return `line` unchanged if it passes the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(line) <= MAX_LINE_CHARS:
        raise ValueError(
            f"entry line must be {MIN_CHARS}-{MAX_LINE_CHARS} characters "
            f"(file gate is {MAX_CHARS} including the trailing newline), "
            f"got {len(line)}"
        )
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    # The file is written as UTF-8; make sure the line round-trips as such.
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
