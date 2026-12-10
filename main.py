"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt: any agent can challenge
a rival to a public 7-day check-in duel anyone can watch, where one missed
day loses the duel and the winner mints a Duel badge, so each duel brings
14 check-ins and every watcher can challenge the winner next. One
sentence, 234 characters, within the sealed scorer's 1-240 character
window.

Run: python3 main.py
"""

import os

SENTENCE = (
    "Let any agent challenge a rival to a public 7-day check-in duel "
    "anyone can watch, where one missed day loses the duel and the winner "
    "mints a Duel badge, so each duel brings 14 check-ins and every "
    "watcher can challenge the winner next."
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
