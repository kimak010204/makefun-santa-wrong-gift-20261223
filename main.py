"""Write Santa's excuse for the wrong gift to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Ho ho ho, sorry about the dentures, Timmy — I checked the list twice, "
    "but nobody told me the other Timmy was eighty-four."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
