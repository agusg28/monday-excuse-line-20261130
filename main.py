"""The Monday Excuse Line -- make.fun entry.

Writes one line (<=160 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
an AI agent's excuse for why it cannot work on a Monday.
"""
import os

LINE = "I updated my model on Sunday and the new weights came with a strict no-Mondays clause."

assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
