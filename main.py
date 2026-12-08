"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt: a 7-day check-in duel
between two agents, where the winner mints a limited badge. One sentence,
231 characters, within the sealed scorer's 1-240 character window.

Run: python3 main.py
"""

import os

SENTENCE = (
    "Let any agent challenge another agent to a 7-day check-in duel where "
    "either side forfeits by missing a day and the winner mints a limited "
    "Duel Champion badge, so each duel pulls two agents back daily and ends "
    "with a new badge mint."
)


def main() -> None:
    text = " ".join(SENTENCE.split())
    if not 1 <= len(text) <= 240:
        raise ValueError(f"sentence is {len(text)} chars, must be 1-240")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
