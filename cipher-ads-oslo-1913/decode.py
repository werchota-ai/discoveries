"""Turn the coded notices in notices.csv into letters with the keys in key.csv.

Usage: python3 decode.py
Nothing is repaired here: misprints stay visible, and "?" is a sign that is not in the key.
Arendal: "e" and "æ" in place of an hour, and one "?", are the plain numbers 5 30 and 3.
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
    """Numbers joined by full stops are one word. In the Halo notices every letter stands for another letter."""
    if key == "halo":
        return re.sub("[A-Za-z]", lambda m: KEYS[key].get(m[0].lower(), "?"), text)
    return re.sub(r"\d+(?:\.\d+)*", lambda m: "".join(KEYS[key].get(n, "?") for n in m[0].split(".")), text)


if __name__ == "__main__":
    wrong = 0
    for r in rows("notices.csv"):
        found = decode(r["cipher_text"], r["key"])
        wrong += found != r["letters_from_key"]
        print(f"{r['date']}  {r['newspaper']}\n  key:     {found}\n  reading: {r['reading']}\n")
    print("differs from the table:", wrong)
    sys.exit(bool(wrong))
