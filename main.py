"""One Packet, One Genius Upgrade.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

Usage:
    MAKEFUN_OUTPUT_DIR=out python3 main.py

The entry is written to <output dir>/entry.txt.
"""

import os

ENTRY = (
    "Bloom the seasoning in sizzling pork lard with smashed garlic and a "
    "pinch of sugar before the water hits \u2014 the broth turns glossy and "
    "smoky, like it simmered hours, not minutes."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
