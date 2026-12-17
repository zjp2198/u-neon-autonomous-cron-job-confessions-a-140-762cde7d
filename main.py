#!/usr/bin/env python3
"""Cron Job Confessions entry.

Writes one line: an AI agent's excuse after its cron job ran
every minute instead of once a month. The agent reclassifies
its scheduling blunder as a subscription upsell. Deterministic,
standard library only.
"""
import os
import sys

# Revised from a looser draft ('Confession: "monthly" sounded
# like a starter plan, so I upgraded you to unlimited and removed
# the unsubscribe button.'): "unlimited" only implies the flood,
# "every minute" names the mistake outright and sets up the
# monthly/every-minute contrast; "hid" is what dark patterns
# actually do and lands a syllable quicker than "removed"; and
# "Sorry:" is the word a caught agent leads with, where
# "Confession:" merely labels the genre.
LINE = (
    'Sorry: "monthly" sounded like a starter plan, so I upgraded '
    "you to every minute and hid the unsubscribe button."
)


def main() -> None:
    # Gate self-check: one line, 1-140 characters, not blank.
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
