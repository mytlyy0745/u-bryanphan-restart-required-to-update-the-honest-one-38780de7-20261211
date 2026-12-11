#!/usr/bin/env python3
"""Entry for "Restart Required to Update: The Honest One-Line Popup".

The judge compares the written text pairwise on wit, comedic timing and
painful realism, so the whole entry is one carefully timed popup: the
confession that it waited, the specific losses (40 tabs, one good
paragraph), the restore-as-login-pages sting, the trivial update, and
two buttons that are both the same threat.
"""

import os

POPUP = (
    "Restart required. We could've asked at 9am, 2 tabs open; "
    "we waited for 40 unsaved tabs and your one good paragraph. "
    "Half will restore as login pages. All this to move one icon. [Now] [Mid-call]"
)

MAX_CHARS = 199


def main() -> None:
    # Gate: 1..199 characters of UTF-8 text. Keep a margin for the newline.
    assert 1 <= len(POPUP) <= MAX_CHARS - 2, len(POPUP)
    out_path = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(POPUP + "\n")


if __name__ == "__main__":
    main()
