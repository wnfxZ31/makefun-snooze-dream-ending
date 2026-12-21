"""One-line excuse for hitting snooze.

The joke is a story the sleeper refuses to leave unfinished:
the dream has just reached the one scene real life never
delivers, waking up rested. Asking the alarm for five more
minutes becomes protecting an ending, not laziness, and the
spoiler wording gives the bargaining a straight face. It is
one sentence, spoken to the alarm, asking for exactly the
five minutes the brief names, and it sounds like a real
sleepy person negotiating rather than a gag aimed over the
alarm's head. Revision: the alarm is now the would-be spoiler
and real mornings keep cancelling the rested ending, which
sharpens the villain and the stakes without losing the
sleepy politeness of the opening plea.
"""

import os
import stat

LINE = (
    "Please, five more minutes — my dream finally reached the "
    "part where I wake up rested, and I'm not letting an alarm "
    "spoil the one ending real mornings keep cancelling."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
             | stat.S_IROTH)


if __name__ == "__main__":
    main()
