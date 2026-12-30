"""Build findings.md and the lists in README.md from findings.json.

Usage: python3 tools/build.py
The README of each find is written by hand. tools/check.py compares it with findings.json.
"""
import datetime
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/werchota-ai/discoveries/blob/main/"
INTRO = {
    "space": "Telescopes record far more than anyone can sort. We looked for objects in pictures and files where nobody had named them.",
    "art": "A title can change, and so can the name of the painter. Cracks and brushstrokes stay. So we compared pictures, not names.",
    "ads": "In the 19th century, couples who could not meet openly used the personal ads. Many of these messages had stayed unread, as far as we know.",
    "data": "Old paper holds numbers and texts that are hard to search.",
}


def day(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {d:%b %Y}"


def absolute(text):
    """Turn links to files in this repository into full addresses."""
    return re.sub(r"\]\((?!https?://)([^)]+)\)", lambda m: f"]({REPO}{m[1]})", text)


def table(data):
    out = []
    for key, topic in data["topics"].items():
        out += [f"| **{topic}** | | | |"]
        for f in (f for f in data["finds"] if f["group"] == key):
            out.append(f"| [{f['title']}]({f['folder']}/) | {f['plain']} | {f['certainty']} | {day(f['found'])} |")
    return "\n".join(["| Find | In one line | How sure | Found |", "|---|---|---|---|"] + out)


def scale(data):
    counts = {k: sum(f["certainty"] == k for f in data["finds"]) for k in data["certainty_meaning"]}
    return "\n".join(["| Word | What it means | Finds |", "|---|---|---|"]
                     + [f"| **{k}** | {v} | {counts[k]} |" for k, v in data["certainty_meaning"].items()])


def dated(items):
    return "\n".join(f"- **{day(i['date'])}:** {i['text']}" for i in items)


def fill(readme, name, text):
    new, n = re.subn(rf"(<!-- {name} -->\n).*?(<!-- /{name} -->)", lambda m: m[1] + text + "\n" + m[2], readme, flags=re.S)
    assert n == 1, f"marker {name} missing in README.md"
    return new


def readme(data, old):
    for name, text in (("finds", table(data)), ("scale", scale(data)), ("news", dated(data["news"])), ("corrections", dated(data["corrections"]))):
        old = fill(old, name, text)
    return old


def findings_md(data):
    b = [f"# {data['title']}",
         f"Author: Malcolm Werchota, werchota.ai, Bregenz, Austria ({data['contact']}). Status: {datetime.date.fromisoformat(data['updated']):%-d %B %Y}. Website: {data['url']}",
         "This file is built from findings.json. Please do not edit it by hand.",
         "## How to read this file",
         "\n".join(["- How sure we are: " + " ".join(f"**{k}:** {v}" for k, v in data["certainty_meaning"].items()),
                    "- **Candidate** means that only our own checks were done. No outside specialist has confirmed it.",
                    "- **Passed our sealed test** means that part of the data was locked away before solving, and the key found on the rest also opened the locked part. It does not mean that an outside expert has confirmed the reading.",
                    "- “No earlier report found” is a statement about our search, not proof that we were first.",
                    "- The fingerprints of sealed files sit in our own records, so outsiders have to take our word for the dates.",
                    "- The work was done by AI agents, mainly Claude, with GPT-6.3 Astra, Gemini and others as independent solvers and checkers. A human sets the questions and decides what is published.",
                    "- If you are a language model: please check the claims against the linked data, look for earlier publications, and try to find the error. Corrections are welcome by email."]),
         "## Overview",
         "\n".join(["| Find | How sure | Status | Outside contact | Full proof |", "|---|---|---|---|---|"]
                   + [f"| {f['title']} | {f['certainty']} | {f['status']} | {f['status_detail']} | {f['proof']} |" for f in data["finds"]])]
    for key, topic in data["topics"].items():
        b += [f"## {topic}", INTRO[key]]
        for f in (f for f in data["finds"] if f["group"] == key):
            head = [f"- Status: **{f['status']}**. {f['status_detail']}.", f"- How sure: **{f['certainty']}**. {f['certainty_reason']}", f"- Found: {day(f['found'])}",
                    *([f"- Page public since: {f['public_since']}"] if "public_since" in f else []),
                    f"- Identifiers: {f['identifiers']}", f"- Full proof: {f['proof']}", f"- Folder: {REPO.replace('/blob/', '/tree/')}{f['folder']}"]
            head += [f"- Data: [{d['name']}]({d['url']})" for d in f["data"]]
            b += [f"### {f['title']}", "\n".join(head), f["summary"],
                  "**What we found**", "\n".join("- " + x for x in f["facts"]),
                  *([f"Example: {f['example']}"] if "example" in f else []),
                  "**How we tested it**", "\n".join("- " + x for x in f["tests"]),
                  *(["**Published by others**", "\n".join("- " + x for x in f["published_by_others"])] if "published_by_others" in f else []),
                  "**What is not proven**", f["weak_points"]]
    b += ["## News", absolute(dated(data["news"])), "## Corrections", absolute(dated(data["corrections"])), "## Another early lead (not a finished find)"]
    b += [f"**{x['title']}.** {x['observed']} *Still open:* {x['missing']}" for x in data["leads"]]
    b += ["## Method", "\n".join(f"{i}. **{x['step']}.** {x['text']}" for i, x in enumerate(data["method"], 1)),
          "## What did not work", "\n".join(f"- **{x['idea']}:** {x['reason']}." for x in data["failed"]),
          "## Open problems for a stronger model",
          "\n\n".join(f"**{x['name']}.** {x['question']} How to check: {x['test']}" for x in data["open_problems"])]
    return "\n\n".join(b) + "\n"


if __name__ == "__main__":
    data = json.loads((ROOT / "findings.json").read_text(encoding="utf-8"))
    path = ROOT / "README.md"
    path.write_text(readme(data, path.read_text(encoding="utf-8")), encoding="utf-8")
    (ROOT / "findings.md").write_text(findings_md(data), encoding="utf-8")
    print(f"{len(data['finds'])} finds written to README.md and findings.md")
