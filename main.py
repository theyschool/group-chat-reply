#!/usr/bin/env python3
"""Write one reply that ends a heated group-chat argument.

Drafts considered (judged on: actually ends the chat, funny,
relatable, original, punchy within 25 words):

 1. Quick poll: who here is arguing to win, and who just forgot lunch?
 2. Motion to table this until tomorrow, when we all cringe at it.
 3. Nobody's opinion changed, but everyone's typing speed improved. Progress?
 4. New rule: whoever replies next voice-notes it in a British accent.
 5. We're all just defending our first message now. Especially me.
 6. Screenshot this, read it in six months, tell me who won.
 7. Official ruling: both sides win. Prize is drinking some water.
 8. This fight has more messages than our actual plans do.
 9. Whoever wins gets to explain this to Grandma at dinner.
10. Forty minutes on this. The group photo will take longer.
11. New topic: who still has my charger from 2023?
12. Traditional settlement: whoever cares least wins by default.
13. This chat is not a courtroom, and none of us passed the bar.
14. We are now arguing about the argument. Final boss. Log off.
15. Hold on, popcorn -- actually no, water for everyone first.

Most of these comment on the fight; the winner should change the
incentive inside it, so silence itself becomes the prize.
"""

import os

# Final pick, after re-reading the drafts: the Grandma line (#9) is
# relatable but invites a reply ("not me"), so the fight continues.
# This one flips the incentive instead -- replying means losing, so
# the fastest way to win is to stop. Deadpan setup, punchline last.
ENTRY = "Plot twist: whoever stops typing first wins this argument. I already agree with them. Go."

MAX_WORDS = 25
MAX_CHARS = 280


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= MAX_WORDS, f"{len(words)} words"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"{len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
