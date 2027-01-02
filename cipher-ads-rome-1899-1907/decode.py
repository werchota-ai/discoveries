"""python3 decode.py "Tedacco sebiqa mqibadna hqizzoi"  ->  Potessi volare fraletue braccia"""
import sys
KEY = dict(a="e", b="l", c="s", d="t", e="o", f="g", g="d", h="b", i="a", m="f", n="u", o="i", p="m", q="r", r="n", s="v", t="p", u="z", z="c")
def decode(text):
    return "".join(KEY.get(c, KEY.get(c.lower(), c).upper() if c.isupper() else c) for c in text)
if __name__ == "__main__":
    print(decode(" ".join(sys.argv[1:])))
