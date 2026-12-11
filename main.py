#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe to the grader's output file.

The line names three ordinary ingredients (mushrooms, garlic butter,
parmesan) and the one trick that makes the dish taste expensive: roast
them in a single pan until the edges char, so the $40 steakhouse side
arrives with no steak required.
"""

import os

LINE = (
    "Mushrooms, garlic butter and parmesan, roasted in one pan until "
    "the edges char \u2014 tastes like the $40 steakhouse side, no steak required."
)


def main() -> None:
    # The gate accepts 1 to 160 characters; fail loudly instead of
    # writing a line the scorer would refuse.
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"recipe line is {len(LINE)} characters, must be 1-160")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
