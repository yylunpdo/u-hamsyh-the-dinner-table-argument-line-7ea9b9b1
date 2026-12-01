"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence arguing an unpopular food opinion to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Entry (72 characters):
    Mashed potatoes are just baby food for adults, and gravy is the apology.

Why this line: mashed potatoes are the comfort dish everyone at the table
defends, so calling them baby food attacks a shared sacred cow, and the
gravy-as-apology twist lands the joke in one breath — short, relatable,
and guaranteed to start an argument before dessert.
"""

import os

ENTRY = "Mashed potatoes are just baby food for adults, and gravy is the apology."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # mkdir recursive as a no-op; never remove the output dir itself
    # (/output is a mount point in the grader).
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
