# SPDX-License-Identifier: MIT
"""Write one funny excuse for eating the last Christmas cookie."""

import os

ENTRY = "I ate the last Christmas cookie to prevent a custody battle — one cookie, six cousins, so I nobly took the fall."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
