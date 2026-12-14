"""One-line alarm-clock excuse, in the clock's own voice.

Craft notes. Candidates considered and rejected:
- "My batteries died at 6:58. Honestly? Best two minutes of my life."
  Rejected: dead-battery is the family's most worn prop, and the
  punchline is about the clock, not the owner.
- "You threw me across the room yesterday. Today I chose peace."
  Rejected: the thrown-clock image is in the brief itself, so half the
  field will use it; also needs yesterday's setup to land.
- "I was going to ring, but your hand was already hovering over snooze
  like a threat." Rejected: decent image, but it explains instead of
  accusing, and the twist arrives too early.
- "Sorry, I saw your face at 6:59 and decided we both needed the day
  off." Rejected: funny, but any appliance could say it; nothing
  alarm-specific carries the joke.
- "You set me for 7, hit snooze till 8, then blamed me -- I'm a clock,
  not your manager." Rejected: two jokes competing, and the second one
  is the weaker.

Winner: it opens with a flat denial of the charge ("I rang at 7:00"),
then turns the owner's own snooze habit into shared blame with the
deadpan "group decision". Concrete time, concrete button, twist in
the last three words, and the clock sounds genuinely aggrieved rather
than cute.
"""

from pathlib import Path

ENTRY = "I rang at 7:00. You hit snooze nine times, so I took it as a group decision."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()

# Craft note: reread the line and kept the alarm-clock twist intact —
# the joke lands because the excuse blames the alarm for doing its job too well.
