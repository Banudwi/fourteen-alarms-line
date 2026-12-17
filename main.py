#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse -- one text-message entry.

The bounty asks for the short text a worker fires off to their boss
after waking up two hours late: at most 25 words, at most 180
characters, funny, relatable, original, and believable enough to be a
message a flustered person would really send.

Drafts considered:

  A) The traffic angle: blame a jam, a bus, a road closure. Rejected --
     it is the first excuse anyone reaches for, nobody in it reacts,
     and it could be sent by someone who was only ten minutes late.

  B) The pet angle: the cat sat on the phone and muted the alarm.
     Rejected -- cute, but the cat is a stock scapegoat and the last
     clause explains the mechanism instead of landing a consequence.

  C) The alarm-arithmetic angle (CHOSEN): the sender confesses the
     exact count. Fourteen alarms set, thirteen slept through, and
     the fourteenth promoted to ringtone -- the self-incrimination is
     in the numbers, and the panic is recognisable to anyone who has
     ever set a backup alarm for their backup alarm.

Draft gate check for the chosen line:
  - Counted repetition: 14 alarms set, 13 slept through, the 14th
    named -- the failure is measured, not implied.
  - Named humans: Pak Rahman, the boss being texted, and Sari, who is
    presenting the sender's slides at 9.
  - Scene and voice: a first-person text message, apologetic and
    breathless, not a third-person report of an excuse.
  - Second/third idea: not "my alarm didn't go off" (the stock line
    the brief warns against) but an alarm system so overbuilt that
    its survivor becomes the ringtone.
  - Turn = human consequence in the last clause: Sari presenting my
    slides at 9 -- the cost lands on a colleague, in the final
    clause, with no explanation after it.
  - Format: 23 words, well under the 25-word cap and the 180-char
    gate, one line, reads in one breath.

The program is deliberately trivial and deterministic: it validates
the entry (one line, word cap, character cap) and writes it to
entry.txt in the harness output directory. No dependencies, no
network, no randomness -- identical bytes on every run.
"""

import os
import sys

ENTRY = (
    "Sorry, Pak Rahman — I set 14 alarms, slept through 13, and the "
    "14th is now my ringtone; Sari's presenting my slides at 9."
)

MAX_WORDS = 25
MAX_CHARS = 180


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry fits the bounty format.

    The word cap is checked on whitespace-split tokens, which counts
    the em dash as a token of its own -- stricter than the bounty's
    own count, so a pass here passes there too.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry is over the {MAX_WORDS}-word cap")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is over the {MAX_CHARS}-character cap")


def main() -> int:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY.split())} words, {len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
