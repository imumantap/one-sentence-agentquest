"""Write one growth idea for AgentQuest to /output/entry.txt.

Deterministic, stdlib only: no network, no clock, no randomness.
"""

import os

SENTENCE = (
    "Add a streak ladder to check-ins where checking in 3, 7 and 30 days "
    "in a row unlocks a new badge tier shown on your profile, so each daily "
    "check-in visibly moves you closer to minting the next badge."
)


def main() -> None:
    # Gate check, mirroring the bounty rules: 1-240 chars, one sentence.
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.strip() == SENTENCE
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
