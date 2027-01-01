"""Turn the coded notices in notices.csv into words with key.csv and letters.csv.

Usage: python3 decode.py [date, for example 1870-08-22]
"360,54" is page 360, word 54 on that page of Landais, Petit dictionnaire des dictionnaires français (Paris, Didier, 1860). "#528" is a single number: the page on which a letter begins.
Words that the newspaper printed openly stay as they are. Nothing is repaired: <479,19> is a code that is not in the key.
It ends with an error if a line differs from the column words_from_key.
"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    with open(HERE / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


KEY = {r["page_and_number"]: r["word"] for r in rows("key.csv")}
LETTER = {"#" + r["page"]: r["letter"] for r in rows("letters.csv")}


def word(sign):
    if re.fullmatch(r"\d+,\d+", sign):
        return KEY.get(sign, f"<{sign}>")
    return LETTER.get(sign, f"<{sign[1:]}>") if sign[0] == "#" else sign


if __name__ == "__main__":
    wrong = 0
    for r in rows("notices.csv"):
        found = " ".join(word(s) for s in r["coded_text"].split())
        wrong += found != r["words_from_key"]
        if len(sys.argv) < 2 or r["date"] == sys.argv[1]:
            print(f"{r['date']}\n  {found}\n  in short: {r['in_english_short']}\n")
    print("differs from the table:", wrong)
    sys.exit(bool(wrong))
