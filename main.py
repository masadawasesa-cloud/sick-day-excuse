#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Sick-Day Excuse" bounty.

The whole entry is one line: a sick-day text someone could actually
send their boss. It opens with the most believable excuse there is,
food poisoning, and lets the laugh arrive through the logistics —
the phone charger has moved into the bathroom, so the sender closes
with a polite administrative request: please update my address
with HR.

Running this program writes that line, word for word, to entry.txt
in the output directory (/output, or $MAKEFUN_OUTPUT_DIR when set).
"""

import os

EXCUSE = "Can't come in today. Food poisoning. I've moved my phone charger into the bathroom. Please update my address with HR."


def main():
    # The gate takes UTF-8 text of 1 to 200 characters, nothing else;
    # guard the one thing this program promises before writing it.
    assert 1 <= len(EXCUSE) <= 200, "the excuse must fit the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
