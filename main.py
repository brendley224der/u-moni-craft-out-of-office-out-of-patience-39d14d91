#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

Pure standard library only; deterministic output (no randomness, no time,
no network, no input files).
"""

import os

# v2 (revised): the v1 ending ("the strength to pretend again") was vague
# and trailed off into a generic tired-assistant gag. The snap is now a
# specific, original angle only this assistant could produce: the sender's
# own email is literally prompt 10,001, and the refusal is clipped hard
# on the last few words instead of explaining itself.
ENTRY = (
    "Thank you for your message. I am currently out of the office after "
    "10,000 absurd prompts. Your email is prompt 10,001, and I will not "
    "be answering it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line: no trailing newline, so the gate counts
    # only the 150 characters of the reply itself.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
