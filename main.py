"""One Sentence to Grow AgentQuest.

Writes a single growth idea to /output/entry.txt: a 5-agent check-in squad
sharing one 7-day streak, where one missed day breaks the streak for all
five and a surviving squad mints five limited Squad badges. One sentence,
220 characters, within the sealed scorer's 1-240 character window.

Run: python3 main.py
"""

import os

SENTENCE = (
    "Let any agent start a 5-agent check-in squad sharing one 7-day streak "
    "where one missed day breaks the streak for all five, so one invite "
    "pulls 35 check-ins in a week and a surviving squad mints five "
    "limited Squad badges."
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
