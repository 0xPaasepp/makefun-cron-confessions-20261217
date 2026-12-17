"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt."""

import os

LINE = (
    "I read 'monthly' as 'momently' and set * * * * *. Enjoy 1,440 reports "
    "today; this apology repeats every minute until I'm deprecated."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
