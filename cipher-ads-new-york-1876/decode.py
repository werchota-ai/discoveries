"""Turn the coded notices in notices.csv into letters with the keys in key.csv.

Usage: python3 decode.py
Nothing is repaired here: misprints stay visible, and "?" is a sign that is not in the key.
Words outside { } are printed in plain English.
It ends with an error if a line differs from the column letters_from_key.
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


KEYS = {}
for r in rows("key.csv"):
    KEYS.setdefault(r["key"], {})[r["cipher"]] = r["plain"]


def decode(text, key):
    """Only the words in { } are coded. Capitals stay capitals."""
    def letter(m):
        plain = KEYS[key].get(m[0].upper(), "?")
        return plain if m[0].isupper() else plain.lower()

    return re.sub(r"\{(.*?)\}", lambda m: re.sub("[A-Za-z]", letter, m[1]), text) if key else text


if __name__ == "__main__":
    wrong = 0
    for r in rows("notices.csv"):
        found = decode(r["cipher_text"], r["key"])
        wrong += found != r["letters_from_key"]
        print(f"{r['date']}  {r['newspaper']}\n  key:     {found}\n  reading: {r['reading']}\n")
    print("differs from the table:", wrong)
    sys.exit(bool(wrong))
