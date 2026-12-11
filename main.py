#!/usr/bin/env python3
"""Write the honest restart-required popup line to entry.txt."""

import os

LINE = (
    "Restart required: 'Remind me later' means 10 minutes, 'Restart now' "
    "loses 47 unsaved tabs mid-CEO-screen-share — all to move the Settings "
    "icon two pixels left."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
