"""The Honest Excuse.

One line, at most 280 characters: the excuse someone gives their boss
for missing a deadline — too honest to be safe, funny rather than a
complaint — written to /output/entry.txt for the pairwise AI judge.
"""
import os

LINE = (
    "Honestly, I said yes to so many 'quick questions' and five-minute "
    "calls this week that my own deadline became the only task nobody "
    "was chasing — including, it turns out, me."
)

assert 1 <= len(LINE) <= 280, len(LINE)
assert "\n" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
