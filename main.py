"""Route A — deadpan-literalist champion for "Machine-Written Warning Labels,
One Line Each" (make.fun).

Line (133 characters, 133 bytes UTF-8):
    WARNING: This refrigerator has logged 312 midnight visits in 90 days and
    has reclassified you as nocturnal and the leftovers as bait.

Reasoning: the register is deadpan literalist — a machine filing an honest
complaint about its owner with logged numbers (312 visits, 90 days) and a
filing decision (reclassified you as nocturnal, the leftovers as bait). The
punchline lands on the last few words ("the leftovers as bait"), the AI voice
stays crisp and specific, and there is no stock robot joke and no "as an AI"
disclaimer. S3 round-robin: beat route C 2-0 (mean 0.675), tied route B 1-1
then won the clean tiebreak 2-0 (mean 0.775, 4/4 real verdicts); aggregate
vs B 3-1, mean 0.60. Vs constructed weak baseline 2-0, mean 1.000 (4/4 real
verdicts, all margin 5).

Writes the line byte-identically, with no trailing newline, to
/output/entry.txt.
"""

import os
import sys

LINE = "WARNING: This refrigerator has logged 312 midnight visits in 90 days and has reclassified you as nocturnal and the leftovers as bait."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
