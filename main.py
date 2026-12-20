"""Wi-Fi dies: a tiny router funeral that ends in a borrowed hotspot.

Revision note: eulogies, cake, then the password — the backup plan
escalates in one sentence and lands on "in the name of healing".
"""

import os

ENTRY = (
    "When the Wi-Fi dies, I hold a tiny funeral for the router, make my kids "
    "deliver eulogies, invite the neighbor over for cake, and by dessert I've "
    "borrowed his hotspot password in the name of healing."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
