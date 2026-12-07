#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: write a short, reasoned BTC forecast.

The program writes one fixed text (749 characters) to entry.txt: a
grounded Bitcoin outlook built from 7 December 2026 market data — the
4-5 December flush and bounce, spot-ETF flows, and the 8-9 December
FOMC meeting — ending in a $50,000 Christmas Day call with a range,
a confidence level, and a falsification trigger.
"""

import os

ENTRY = """Call: Bitcoin $50,000 on Christmas Day, range $45,000-$55,000, confidence 60%. BTC is $47,100 on 7 December, up 6.7% in a day, and the bounce has structure: the flush from $53,638 on 4 December to $40,833 on 5 December, the lowest since January 2024, cleared leveraged longs, and buyers held $41,000 on two closes before a $47,201 close on 6 December, a 15% recovery off the low. The drag is real but easing: spot ETFs, led by BlackRock's IBIT, lost $1.4 billion in December's first four sessions, yet 2 December's +$190.2 million inflow snapped a 10-session outflow streak. The Fed meets 8-9 December, about 90% priced to hike 25bp on 9 December to 4.00-4.25%. Wrong if Bitcoin closes a day below $44,000, which would mean the $41,000 level failed."""


def main() -> None:
    data = ENTRY.encode("utf-8")
    assert 1 <= len(data) <= 800, f"entry must be 1-800 bytes, got {len(data)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    written = os.path.getsize(path)
    assert written == len(data), f"wrote {written} bytes, expected {len(data)}"


if __name__ == "__main__":
    main()
