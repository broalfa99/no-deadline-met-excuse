#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun entry.

Writes one single-line joke giving an excuse for a missed deadline
(<= 200 chars) to /output/entry.txt.

Candidates judged against the brief (excuse first, then funny, one-line
form, sounds human, fresh angle):
 1. "The deadline and I agreed to meet at noon — it showed up, I ghosted
    it, and now it won't return my calls." — decent, but ghosting is tired.
 2. "I didn't miss the deadline; I gave it a head start and it still beat
    me to the finish line." — too close to our earlier "0.4 seconds"
    entry's angle; dropped.
 3. "My calendar moved the deadline to yesterday while I was busy
    rescheduling it to tomorrow." — clever but reads like a riddle.
 4. "I was going to finish on time, but the deadline filed a restraining
    order against my to-do list." — legal-joke angle, punch lands flat.
 5. "The deadline was due at five — I submitted at five, just in a
    different timezone, on a different planet." — timezone gag, overused.
 6. "I treated the deadline like a gym membership: paid for it, ignored
    it, and felt guilty every January." — funny image, but the excuse
    itself is weak (it admits neglect without a turn).
 7. "The deadline didn't sneak up on me — it camped outside my door for
    a week and I pretended not to be home." — strong, human, fresh.
 8. "I missed the deadline because I was too busy writing the excuse for
    missing the deadline." — meta, but a known trope.
 9. "My laptop crashed, my Wi-Fi died, and my motivation filed for early
    retirement — the deadline never stood a chance." — a list, not one line.
10. "The deadline was more of a suggestion, and honestly, it suggested
    the wrong day." — cute, but the punch is thin.
11. "I finished the work on time; the deadline just left early without
    telling me." — confusing: finished on time yet missed it.
12. "I gave the deadline a two-week head start and it still lapped me."
    — same family as #2; dropped.

Winner: a polish of #7. "Knocked for a week straight" keeps the
persistence, "hid behind the couch like it was a debt collector" lands
the punch at the end with a fresh, very human image — something a person
cornered would actually say, exaggerated just enough. Verified: 98
characters, one sentence, no trailing newline in the entry file.
"""

import os

LINE = (
    "The deadline knocked for a week straight, and I hid behind "
    "the couch like it was a debt collector."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
