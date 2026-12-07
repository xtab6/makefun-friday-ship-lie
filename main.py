#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

Writes a single line to /output/entry.txt: the most convincing lie a
developer tells themselves right before shipping on a Friday.

The lie: it is 4:59 on a Friday, the merge is going in, and the only
thing standing between the developer and a ruined weekend is the fact
that the alerts land in an inbox they will not open until Monday. The
self-deception is not that the deploy is safe — it is that not seeing
it break is the same as it not breaking.
"""

import os

LIE = "Friday 4:59, merging now \u2014 if it breaks, the alerts go to the inbox I open on Mondays."


def main() -> int:
    line = LIE.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line:
        raise ValueError("entry must not be only white space")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, must be 1-140")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output folder, never remove it:
    # the grader mounts that folder and removing it fails with EPERM.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(entry_path, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
