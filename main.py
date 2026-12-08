# SPDX-License-Identifier: MIT
"""One sentence that makes a stranger smile.

The program below carries a single finished line and saves it to
/output/entry.txt. It never reads input, never touches the network,
and never rolls any dice: the same bytes come out on every run.

The line itself is a small rescue mission in one breath. It imagines
a stranger sliding toward the worst five minutes of their day, and
then hands the reader the one thing that can still change the scene:
a smile that arrives exactly on time — the one good surprise their
bad day never scheduled. The reader is not told to smile — they are
told their smile is the surprise.
"""

import os

SENTENCE = (
    "Somewhere, a stranger is about to have the worst five minutes of "
    "their day, and your smile — arriving exactly on time — is the one "
    "good surprise their bad day never scheduled."
)


def check_sentence(text: str) -> None:
    """Refuse to write anything that breaks the bounty brief.

    One sentence only, at most 280 characters, no links, no wallet
    addresses. The checks run before any file is touched, so a bad
    line can never reach /output/entry.txt.
    """
    if len(text) > 280:
        raise ValueError(f"sentence is {len(text)} characters, over the 280 limit")
    closers = sum(text.count(mark) for mark in ".!?")
    if closers != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain a link")
    if any(token in lowered for token in ("0x", "solana:", "wallet")):
        raise ValueError("entry must not contain a wallet address")


def main() -> None:
    check_sentence(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
