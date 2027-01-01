"""Half-alphabet swap of the notice in Correio da Manha, Rio de Janeiro, 17 and 18 March 1909.
python3 decode.py "Dfgjubc-hq eiq ci jcyhmg"   works in both directions; accents and plain numbers stay as they are"""
import sys
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVXY"  # 24 letters, no W and no Z

def swap(text):
    out = []
    for c in text:
        i = ALPHABET.find(c.upper())
        d = c if i < 0 else ALPHABET[(i + 12) % 24]
        out.append(d if c == c.upper() else d.lower())
    return "".join(out)

if __name__ == "__main__":
    print(swap(" ".join(sys.argv[1:]) or "Dfgjubc-hq eiq ci jcyhmg bc dfuaqufc jmdcf"))
