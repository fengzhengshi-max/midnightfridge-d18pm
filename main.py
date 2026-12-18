# SPDX-License-Identifier: MIT
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "I opened the fridge at midnight for a glass of water and left eating "
    "shredded cheese by the handful, like a raccoon who pays rent and knows "
    "exactly where everything is."
)

assert len(LINE) <= 280, f"entry is {len(LINE)} characters; limit is 280"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
