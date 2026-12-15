"""The Honest Excuse: one line for the boss, written to entry.txt."""

import os

LINE = (
    "Sorry it's late — all week I tested whether you still needed it "
    "by not sending it, and your silence kept coming back as a yes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
