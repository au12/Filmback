#!/usr/bin/env python3
"""standard.py - does a camera's repository look and work like the others? docs/standard.md

    standard.py ../filmback-5dc ../filmback-eosr
    standard.py new ../filmback-name "EOS 5DS R" --repo Filmback-5DSR --raw CR2     lays out a new one

GPL-2.0-or-later. Part of Filmback.
"""
import argparse
import json
import os
import re
import shutil
import struct
import subprocess
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
NEW = os.path.join(ROOT, "camera", "new")

# Where a camera differs, and may: docs/standard.md, 12. One that is no longer true has to go.
KNOWN = {
    "5dc": {
        "app/: nothing on the screens says 'Help and report'",
        "app/: nothing on the screens says 'Write a report'",
        "docs/film-lab.md: no part 'What this repository brings to it'",
    },
    "eosr": set(),
}

FILES = """README.md AGENTS.md CLAUDE.md CHANGELOG.md VERSION ROADMAP.md LICENSE Makefile .gitignore icon.svg icon.png
engine/filmback.h app/app.h films/SOURCE web/camera.json web/lab.sh install/prepare-card.sh install/READ-ME-FIRST.txt
tools/films.py tools/release.py tools/chart.py tests/proven.txt docs/OFL.txt .github/ISSUE_TEMPLATE/fault.yml
.github/workflows/build.yml .github/workflows/films.yml""".split()
TARGETS = "host card zip lab screens test clean".split()
README = ["What it does", "Film Lab", "Safe by design", "Install", "Speed", "Limits", "The screens", "More", "Thanks", "License"]
PARTS = {
    "README.md": README,
    "ROADMAP.md": ["Next", "Ideas", "Deferred", "Shipped"],
    "AGENTS.md": ["Never", "How it should stay", "Before a push", "Releases", "Adam's to decide"],
    "docs/install.md": ["What you need", "Updating", "More cards", "Formatting", "Getting rid of it"],
    "docs/using.md": ["Buttons", "Load a film", "Shoot", "Develop", "Settings", "Leaving Filmback out"],
    "docs/films.md": ["How close are they?", "The cartridges", "Your own"],
    "docs/film-lab.md": ["What this repository brings to it"],
    "docs/safety.md": ["What it does to the camera", "What happens if ...", "What the tests look at"],
    "docs/first-run.md": [],
    "docs/troubleshooting.md": ["Starting", "Shooting", "Developing", "Reporting a fault"],
    "docs/how-it-works.md": ["Rolls", "Developing a frame", "Cleaning up", "Speed", "On the camera's side"],
    "docs/development.md": ["Building", "What is where", "Adding things", "Three rules", "The tests", "Releases"],
}
NEVER = ["Never write to the camera", "Never write to a raw", "Never call a function", "Never commit Canon's code", "Never commit people's photos"]
SHOTS = "start home shelf shelf-bw darkroom developed full prints roll settings help".split()
WORDS = ["Develop", "Film", "Settings", "Camera", "White balance", "Even out brightness", "Date on the print", "Prints go", "In a folder for each roll",
         "Beside the raws", "When a roll is full", "Develop it", "Start picture", "Help and report", "Write a report"]
LAB = "https://au12.github.io/Filmback/"
FAMILY = "https://github.com/au12/Filmback#readme"
STANDARD = "https://github.com/au12/Filmback/blob/main/docs/standard.md"
BRITISH = re.compile(r"\b(colour\w*|grey\w*|centre[sd]?|favourite\w*|metres?|litres?|licence\w*|behaviour\w*|neighbour\w*|organis\w+|recognis\w+|realis\w+|analys(?:e|ed|ing)|catalogue\w*|aluminium)\b", re.I)


def read(*path):
    try:
        with open(os.path.join(*path), encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def headings(text):
    return re.findall(r"(?m)^## (.+?)\s*$", re.sub(r"(?ms)^```.*?^```", "", text))


def in_order(want, there):
    at = [there.index(w) for w in want if w in there]
    return at == sorted(at)


def tracked(repo):
    """What is in the repository. In one that isn't in git yet: every file."""
    r = subprocess.run(["git", "-C", repo, "ls-files", "-co", "--exclude-standard", "-z"], capture_output=True, text=True, check=False)
    if r.returncode == 0:
        return [f for f in r.stdout.split("\0") if f]
    return [os.path.relpath(os.path.join(d, f), repo) for d, _, fs in os.walk(repo) for f in fs]


def on_screen(repo):
    """Every text in the program's source, with its quotes and apostrophes put together."""
    out = []
    for folder, _, files in os.walk(os.path.join(repo, "app")):
        for f in files:
            if f.endswith((".c", ".h")):
                text = re.sub(r'"\s*(?:S_QUOTE|APOSTROPHE)\s*"', "'", read(folder, f))
                out += re.findall(r'"((?:[^"\\\n]|\\.)*)"', text)
    return set(out)


def differences(repo):
    bad, files = [], tracked(repo)
    there = set(files)
    bad += [f"{f}: missing" for f in FILES if f not in there]
    bad += [f"docs/screenshots/{s}: missing" for s in SHOTS if not {f"docs/screenshots/{s}.png", f"docs/screenshots/{s}.jpg"} & there]

    for page, want in PARTS.items():
        text = read(repo, page)
        if not text:
            if page not in FILES:
                bad.append(f"{page}: missing")
            continue
        has = headings(text)
        bad += [f"{page}: no part '{w}'" for w in want if w not in has]
        if not in_order(want, has):
            bad.append(f"{page}: its parts are in another order")

    try:
        camera = json.loads(read(repo, "web", "camera.json") or "{}")
    except ValueError:
        camera = {}
        bad.append("web/camera.json: not JSON")
    name = camera.get("name", "")
    readme = read(repo, "README.md")
    if name and f"Filmback for the {name}</h1>" not in readme:
        bad.append(f"README.md: doesn't begin with 'Filmback for the {name}'")
    if '<img src="icon.png" width="132"' not in readme:
        bad.append("README.md: doesn't begin with the icon, 132 wide")
    if readme.count("\n") > 250:
        bad.append("README.md: longer than 250 lines")
    for link, what in ((LAB, "the Film Lab"), (FAMILY, "the other cameras")):
        if link not in readme:
            bad.append(f"README.md: no link to {what}, {link}")
    for page in PARTS:
        if page.startswith("docs/") and f"]({page})" not in readme:
            bad.append(f"README.md: no link to {page}")

    agents = read(repo, "AGENTS.md")
    flat = re.sub(r"\s+", " ", agents)
    bad += [f"AGENTS.md: doesn't say '{n}'" for n in NEVER if n not in flat]
    if STANDARD not in agents:
        bad.append("AGENTS.md: no link to the standard")
    if read(repo, "CLAUDE.md").strip() != "@AGENTS.md":
        bad.append("CLAUDE.md: is not the line @AGENTS.md")
    if not re.fullmatch(r"\d+\.\d+\.\d+", read(repo, "VERSION").strip()):
        bad.append("VERSION: not a version")
    if "ROM*.BIN" not in read(repo, ".gitignore"):
        bad.append(".gitignore: lets a copy of the camera's firmware through")
    bad += [f"{f}: must not be in a repository" for f in files if re.search(r"(?i)(^|/)rom\d?\.bin$|\.(cr2|cr3|fir)$", f)]
    make = read(repo, "Makefile")
    bad += [f"Makefile: no 'make {t}'" for t in TARGETS if make and not re.search(rf"(?m)^{t}\s*:(?!=)", make)]

    try:
        with open(os.path.join(repo, "icon.png"), "rb") as f:
            head = f.read(24)
        if head[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", head[16:24]) != (512, 512):
            bad.append("icon.png: not a PNG of 512 x 512")
    except (OSError, struct.error):
        pass

    if os.path.isdir(os.path.join(repo, "app")):
        said = on_screen(repo)
        bad += [f"app/: nothing on the screens says '{w}'" for w in WORDS if w not in said]

    for f in files:
        if not re.search(r"\.(md|txt|sh|c|h|py|js|mjs|cjs|html|css|yml)$", f, re.I) or f.endswith("OFL.txt"):
            continue
        text = read(repo, f)
        if os.path.abspath(os.path.join(repo, f)) != os.path.abspath(__file__):
            for w in sorted({m.group(0) for m in BRITISH.finditer(re.sub(r"https?://\S+", "", text))}):
                bad.append(f"{f}: '{w}' is British spelling")
        if f.endswith(".md"):
            for link in re.findall(r"\]\(([^)#\s]+)", re.sub(r"(?ms)^```.*?^```", "", text)):
                if "://" not in link and not link.startswith("mailto:") and not os.path.exists(os.path.join(repo, os.path.dirname(f), link)):
                    bad.append(f"{f}: a link to {link}, which isn't there")
        if "(..." in text and f.endswith(".md"):
            bad.append(f"{f}: still has a (... to fill in")
    return camera.get("id", ""), bad


def look_at(repo):
    who, bad = differences(repo)
    known = KNOWN.get(who, set())
    new = [b for b in bad if b not in known]
    new += [f"no longer true, take it out of KNOWN and docs/standard.md: {k}" for k in sorted(known - set(bad))]
    name = os.path.basename(os.path.abspath(repo))
    print(f"{name}: " + (f"{len(new)} things differ from the standard" if new else "as the standard says") + (f", {len(known & set(bad))} known" if known & set(bad) else ""))
    for b in new:
        print("  " + b)
    return not new


def lay_out(o):
    if os.path.isdir(o.folder) and set(os.listdir(o.folder)) - {".git"}:
        sys.exit(f"{o.folder} isn't empty")
    if not re.fullmatch(r"Filmback-[A-Z0-9]+", o.repo):
        sys.exit("--repo is Filmback- and the camera's short name in capitals, such as Filmback-5DSR")
    page = re.sub(r"[^a-z0-9]+", "-", o.camera.lower()).strip("-") + ".md"
    words = {"@CAMERA@": o.camera, "@REPO@": o.repo, "@PAGE@": page, "@RAW@": o.raw.upper(), "@raw@": o.raw.lower()}
    for folder, _, files in os.walk(NEW):
        for f in files:
            to = os.path.normpath(os.path.join(o.folder, os.path.relpath(folder, NEW), {"gitignore": ".gitignore", "camera.md": page}.get(f, f)))
            text = read(folder, f)
            for a, b in words.items():
                text = text.replace(a, b)
            os.makedirs(os.path.dirname(to), exist_ok=True)
            with open(to, "w", encoding="utf-8") as out:
                out.write(text)
    os.makedirs(os.path.join(o.folder, "tools"), exist_ok=True)
    shutil.copy(os.path.join(ROOT, "LICENSE"), o.folder)
    for f in ("films.py", "release.py"):
        shutil.copy(os.path.join(ROOT, "camera", f), os.path.join(o.folder, "tools"))
    shutil.copy(os.path.join(ROOT, "lab", "page", "OFL.txt"), os.path.join(o.folder, "docs"))
    print(f"{o.folder} is laid out. What is missing comes with the steps in docs/standard.md, 11:")


def main():
    if sys.argv[1:2] == ["new"]:
        p = argparse.ArgumentParser(prog="standard.py new")
        p.add_argument("folder")
        p.add_argument("camera", help="as Canon calls it, without the word Canon: EOS 5DS R")
        p.add_argument("--repo", required=True)
        p.add_argument("--raw", required=True, choices=["CR2", "CR3"])
        o = p.parse_args(sys.argv[2:])
        lay_out(o)
        look_at(o.folder)
        return 0
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    return 0 if all([look_at(r) for r in sys.argv[1:]]) else 1


if __name__ == "__main__":
    sys.exit(main())
