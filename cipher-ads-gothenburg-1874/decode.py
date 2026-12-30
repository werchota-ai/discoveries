"""Turn the coded notices in notices.csv into letters with the keys in key.csv.

Usage: python3 decode.py
Nothing is repaired here: misprints stay visible, and "?" is a sign that is not in the key.
The notices of 1880 are machine text of the newspaper, so some wrong letters are errors of the machine.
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

ALPHABET = "abcdefghijklmnopqrstuvwxyzåäö"


def by_place(numbers):
    """August 1880: a is 1, ö is 29. Add 1 at the start of a word, 3 inside, 2 if doubled, 4 if alone, 0 at the end."""
    n, word = [int(x) for x in numbers.split(".")], ""
    for i, x in enumerate(n):
        doubled = x in (n[i - 1] if i else None, n[i + 1] if i + 1 < len(n) else None)
        add = 4 if len(n) == 1 else 2 if doubled else 1 if i == 0 else 0 if i == len(n) - 1 else 3
        word += ALPHABET[x - add - 1] if 0 < x - add <= 29 else "?"
    return word


def decode(text, key):
    """Numbers joined by full stops are one word."""
    if key == "place in the word":
        return re.sub(r"\d+(?:\.\d+)*", lambda m: by_place(m[0]), text)
    return re.sub(r"\d+(?:\.\d+)*", lambda m: "".join(KEYS[key].get(n, "?") for n in m[0].split(".")), text)


if __name__ == "__main__":
    wrong = 0
    for r in rows("notices.csv"):
        found = decode(r["cipher_text"], r["key"])
        wrong += found != r["letters_from_key"]
        print(f"{r['date']}  {r['newspaper']}\n  key:     {found}\n  reading: {r['reading']}\n")
    print("differs from the table:", wrong)
    sys.exit(bool(wrong))
