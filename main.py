#!/usr/bin/env python3
"""Write the Nightshift tagline to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

TAGLINE = (
    "Nightshift measures real x402 agent-payments economy on-chain "
    "\u2014 corrections published, not buried."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
