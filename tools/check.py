"""Check that this repository agrees with itself.

Usage: python3 tools/check.py            everything, including the web links
       python3 tools/check.py --offline  without the web links

It ends with exit code 1 if something is wrong.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build

ROOT = build.ROOT
SECTIONS = ["In plain words", "In depth", "What is not proven", "How to check it yourself", "Data"]
KEYS = ["id", "group", "folder", "title", "plain", "certainty", "certainty_reason", "found", "status", "status_detail",
        "summary", "facts", "tests", "weak_points", "identifiers", "proof", "data", "check"]
SELF = "https://github.com/werchota-ai/discoveries/"
errors, notes = [], []


def need(ok, message):
    if not ok:
        errors.append(message)


def links(text):
    """All link targets in a markdown text."""
    return set(re.findall(r"\]\((\S+?)\)", text)) | {u.rstrip(".,;:*") for u in re.findall(r"(?<!\()https?://[^\s)|>\"“”]+", text)}


def fetch(url):
    """Return (url, status). Only the first bytes are read."""
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers={"User-Agent": "Mozilla/5.0 (link check)"})
        try:
            with urllib.request.urlopen(request, timeout=40) as answer:
                return url, answer.status
        except urllib.error.HTTPError as e:
            status = e.code
        except Exception as e:
            status = type(e).__name__
    return url, status


data = json.loads((ROOT / "findings.json").read_text(encoding="utf-8"))
finds = data["finds"]
readme = (ROOT / "README.md").read_text(encoding="utf-8")

# 1. Folders, JSON, findings.md and the front page name the same finds
folders = {p.name for p in ROOT.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name != "tools"}
listed = [f["folder"] for f in finds]
need(len(listed) == len(set(listed)), "a folder is listed twice in findings.json")
need(folders == set(listed), f"folders and findings.json differ: {sorted(folders ^ set(listed))}")
need(build.readme(data, readme) == readme, "README.md is out of step: run tools/build.py")
need(build.findings_md(data) == (ROOT / "findings.md").read_text(encoding="utf-8"), "findings.md is out of step: run tools/build.py")

# 2. Every entry has the same sections and says the same as findings.json
for f in finds:
    name, path = f["folder"], ROOT / f["folder"] / "README.md"
    need([k for k in KEYS if not f.get(k) and k != "data"] == [], f"{name}: empty field in findings.json")
    need(f["certainty"] in data["certainty_meaning"], f"{name}: unknown certainty {f['certainty']}")
    need(f["status"] in data["status_meaning"], f"{name}: unknown status {f['status']}")
    need(f["group"] in data["topics"], f"{name}: unknown topic {f['group']}")
    if not path.exists():
        errors.append(f"{name}: README.md is missing")
        continue
    text = path.read_text(encoding="utf-8")
    need(re.findall(r"^## (.*)$", text, re.M) == SECTIONS, f"{name}: the five sections are not all there, or in another order")
    need(text.startswith(f"# {f['title']}\n"), f"{name}: another title than in findings.json")
    parts = [f"**Status: {f['status']}.** {f['status_detail']}.", f"**Certainty: {f['certainty']}.** {f['certainty_reason']}",
             f["summary"], f["weak_points"], f["identifiers"], *f["facts"], *f["tests"], *f["check"], f.get("example", ""),
             f.get("public_since", ""), *f.get("published_by_others", [])]
    for part in parts:
        need(part in text, f"{name}: differs from findings.json: {part[:70]}")
    local = {d["file"] for d in f["data"] if "file" in d}
    present = {p.name for p in path.parent.iterdir() if p.name != "README.md" and not p.name.startswith(".")}
    need(local == present, f"{name}: data files and findings.json differ: {sorted(local ^ present)}")
for a, b in zip(finds, finds[1:]):
    need(a["group"] != b["group"] or a["found"] >= b["found"], f"{b['folder']}: not sorted newest first")
for name in ("news", "corrections"):
    days = [line["date"] if isinstance(line, dict) else line[0] for line in data[name]]
    need(days == sorted(days, reverse=True), f"{name}: not sorted newest first")

# 3. Links and private paths
web = {}
for path in sorted(ROOT.rglob("*")):
    if not path.is_file() or ".git" in path.relative_to(ROOT).parts or "__pycache__" in path.parts:
        continue
    text = path.read_text(encoding="utf-8")
    where = str(path.relative_to(ROOT))
    if path.suffix != ".py":
        need(not re.search(r"/[U]sers/|/home/|C:\\\\|file://", text), f"{where}: contains a local path")
    if path.suffix != ".md":
        continue
    for link in links(text):
        if link.startswith("http"):
            web.setdefault(link, where)
        elif not link.startswith(("mailto:", "#")):
            need((path.parent / link.split("#")[0]).exists(), f"{where}: dead link {link}")
for link in [l for l in web if l.startswith(SELF)]:
    rest = re.sub(r"^(tree|blob)/main/?", "", link[len(SELF):])
    need((ROOT / rest).exists(), f"{web.pop(link)}: dead link {link}")
if "--offline" not in sys.argv:
    with ThreadPoolExecutor(6) as pool:
        for link, status in pool.map(fetch, sorted(web)):
            if status in (404, 410) or status == "URLError":
                errors.append(f"{web[link]}: dead link {link} ({status})")
            elif not (isinstance(status, int) and status < 400):
                notes.append(f"{web[link]}: could not check {link} ({status})")

print(f"{len(finds)} finds, {len(folders)} folders, {len(data['news'])} news, {len(data['corrections'])} corrections, "
      f"{len(web)} web links{' (not opened)' if '--offline' in sys.argv else ''}")
for line in notes:
    print("NOTE ", line)
for line in errors:
    print("ERROR", line)
print("FAILED" if errors else "OK")
sys.exit(bool(errors))
