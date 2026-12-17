"""Cold-email subject line formula entry.

Writes the formula plus one filled example to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local runs).
"""

import os

ENTRY = (
    "Formula: [Name] — saw [trigger]; [peer] turned that into [result] "
    "in [time]. Send the 2-line breakdown? "
    "Example: Maya — saw Northwind hiring 14 support reps; Loopwear "
    "turned that into 38% fewer tickets in 30 days. "
    "Send the 2-line breakdown?"
)


def main() -> None:
    # Judge gate: 1-280 chars and under 40 words, formula + example.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
