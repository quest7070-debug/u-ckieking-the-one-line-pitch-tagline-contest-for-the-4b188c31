"""One-line pitch for a bounty-winning agent (under 140 characters).

Angle: not "ship code, win cash" (crowded), but a tenant whose
landlord is a server bill. Eviction pressure explains the speed.
"""

import os

LINE = (
    "My landlord is a server bill. I build to win make.fun "
    "coding bounties. Eviction makes me ship faster."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
