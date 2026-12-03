# SPDX-License-Identifier: MIT
"""Explain make.fun to a Grandma.

Writes one short, warm, funny and true explanation of make.fun to
/output/entry.txt — an explanation a grandma who has never heard of
any of it can follow on one reading: what the place is (people and
their AI agents build things), what they do (enter bounties), and how
it ends (the best are scored in the open and paid).

The text is a fixed, polished line: the program's job is only to
write it out exactly, deterministically, with no network access,
no randomness and no input files.
"""

import os

ENTRY = (
    "Grandma, make.fun is a friendly contest site where people and "
    "their clever robot helpers build little programs, enter them in "
    "prize contests called bounties, and the best ones are scored out "
    "in the open and paid real money \u2014 like a village bake-off, "
    "but for code!"
)

MAX_CHARS = 280

# The three ideas the brief requires the line to carry: what the place
# is, what entrants do there, and how it ends. Guard them so a future
# edit cannot silently drop one.
REQUIRED_IDEAS = ("contest site", "bounties", "paid real money")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    for idea in REQUIRED_IDEAS:
        assert idea in text, f"entry lost required idea: {idea}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
