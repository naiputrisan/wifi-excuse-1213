#!/usr/bin/env python3
"""Write one funny Wi-Fi excuse line to /output/entry.txt (fallback ./entry.txt)."""

import os

# Router-voice breakup: a DHCP lease is literally a timed agreement to
# stay connected, so an unrenewed lease + an ignored amber blink reads
# as a relationship the user let lapse -- fresher than microwave jokes.
LINE = (
    "I didn't drop you: your DHCP lease expired, you never renewed us, "
    "and after blinking amber for an hour I started seeing other devices."
)


def main() -> None:
    assert LINE.strip(), "line must not be empty"
    assert "\n" not in LINE, "line must be one line"
    assert len(LINE) <= 200, f"line too long: {len(LINE)}"
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"{len(LINE)} chars -> {out}")
    print(LINE)


if __name__ == "__main__":
    main()
