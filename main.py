"""One last line from a phone clinging to 1 percent battery.

Draft candidates:
1. I have seen your search history, and I am taking it with me.
2. Tell my charger I loved her, tell the group chat I saw
   everything, and please, one last screenshot of us at full
   brightness.
3. Do not cry; just plug me in and pretend this never happened.

Candidate 2 sounds like the phone itself saying goodbye with a
punch at the end; candidate 1 is a familiar gag and candidate 3
gives up the drama too early.

Revision: candidate 2 never said 1 percent out loud, so the final
line opens with the battery level, drops the pleading filler, and
ends on the dimming screen still trying to look bright.
"""

import os
from pathlib import Path

LINE = (
    "I'm at 1%: tell my charger I loved her, tell the group chat I "
    "saw everything, and take one last screenshot while I still "
    "look bright."
)


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
