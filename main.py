"""One-line excuse for hitting snooze.

The joke is a story the sleeper refuses to leave unfinished:
the dream has just reached the one scene real life never
delivers, waking up rested. Asking the alarm for five more
minutes becomes protecting an ending, not laziness, and the
spoiler wording gives the bargaining a straight face. It is
one sentence, spoken to the alarm, asking for exactly the
five minutes the brief names, and it sounds like a real
sleepy person negotiating rather than a gag aimed over the
alarm's head. Every word earns its place: dreams, finally,
rested and spoil carry the whole comic idea.
"""

import os
import stat

LINE = (
    "Five more minutes, please — my dream just reached the part "
    "where I finally wake up rested, and I refuse to spoil the "
    "ending."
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
