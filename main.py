"""The Houseplant's Long Memory — one-line entry.

Stdlib-only, no network, no inputs. Writes the note to
/output/entry.txt as UTF-8 and reads it back to verify.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

NOTE = (
    "No apology needed — the saucer has been dry since the clocks "
    "changed, and I have been practising my smallest leaf for your return."
)


def main():
    if not 1 <= len(NOTE) <= 200:
        raise ValueError("note must be 1 to 200 characters")
    if not NOTE.strip():
        raise ValueError("note must not be only white space")
    if "\n" in NOTE or "\r" in NOTE:
        raise ValueError("note must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(NOTE)

    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != NOTE:
        raise ValueError("written entry does not match the note")


if __name__ == "__main__":
    main()
