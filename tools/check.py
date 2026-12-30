#!/usr/bin/env python3
"""check.py - is everything here in order, before a camera takes it?

    check.py [the folders of the cameras' repositories, to see if their films.py is this one]

GPL-2.0-or-later. Part of Filmback.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "camera"))
import films  # noqa: E402

bad = []


def check(ok, what):
    if not ok:
        bad.append(what)
        print("WRONG", what)


def git(*words):
    return subprocess.run(["git", "-C", ROOT, *words], capture_output=True, text=True, check=False)


def text(name):
    return films.read(os.path.join(ROOT, name)).decode()


try:
    names = [n for n in films.check_folder(films.FILMS) if films.FILM.fullmatch(n)]
except films.Wrong as e:
    names = []
    check(False, str(e))

# the checks themselves: what they are there for has to be caught
good = b"NAME Test\nSAT 90\nCURVE 0 0 255 255\n"
check(not films.mistakes(good), "a good recipe passes")
for wrong in (b"SAT 90\n", good + b"SATT 90\n", good + b"GRAIN 101\n", good + b"LABEL 40\n", good + b"SAT 80\n", good + b"HUE_SAT 1 2 3\n",
              b"NAME Test\nCURVE 0 0 90 90 80 80\n", b"NAME Test\nCURVE 0 0 9\n", b"NAME Test\nWB SUN\n", b"NAME T\xc3\xa9st\n", b"NAME A name with too many letters\n", good + b"GRAIN x\n",
              good + b"LAYERS 100 0 0 0 100 0 0 0\n", good + b"LAYERS 100 0 0 -50 60 0 0 0 100\n"):
    check(films.mistakes(wrong), f"a mistake is found: {wrong!r}")
check(films.look_of(good) == films.look_of(good + b"DESC Words # and a remark\n") != films.look_of(good + b"SHARP 1\n"), "what can be seen, and what can't")
check(films.cksum(b"123456789") == "930766865 9", "cksum")
if names:
    # pairs from Sharma, Wu and Dalal's test data for CIEDE2000
    d = films.distance([[50, 2.6772, -79.7751], [50, 2.5, 0], [2.0776, .0795, -1.135], [6.7747, -.2908, -2.4247]], [[50, 0, -82.7485], [73, 25, -18], [.9033, -.0636, -.5514], [5.8714, -.0985, -2.2286]])
    check(all(abs(x - y) < 1e-4 for x, y in zip(d, [2.0425, 27.1492, .9082, .6377])), f"CIEDE2000: {d}")
    check(all(len(films.colors(films.FILMS, f)[1]) == 192 for f in names) and len(films.patches()[0]) == 192, "192 colors each")

check("\nSTRENGTH = 1.0 " in text("match/match.py"), "match/match.py makes films at 1x, docs/decisions.md")
with open(os.path.join(ROOT, "match", "films.json"), encoding="utf-8") as f:
    cards = json.load(f)["films"]
for f in names:
    words = {k: v for _, k, v in films.lines(films.read(os.path.join(films.FILMS, f)))}
    if words.get("KIND", "BW") != "BW":
        hand = re.search(rf"(?m)^\| \*\*{re.escape(words['NAME'])}\*\* \| by hand \|", text("docs/matching.md"))
        check(bool(hand) != (f[:-4] in cards), f"{f} has a card in match/films.json, or is *by hand* in docs/matching.md")
        check("LAYERS" in words, f"{f} says what its layers see")
for name, card in cards.items():
    check("strength" not in card, f"match/films.json: {name} has a strength of its own. Every film is at 1x, docs/decisions.md")
    check(name + ".FLM" in names, f"match/films.json: {name} is a film")
    check(os.path.exists(os.path.join(ROOT, "match", "data", card["data"] + ".json")), f"match/data/{card['data']}.json is there")
    check("tones" in card or os.path.exists(os.path.join(ROOT, "match", "look", name + ".FLM")), f"{name} has a look to begin with")

version = text("VERSION").strip()
check(re.search(rf"(?m)^## v{re.escape(version)} — 20\d\d-\d\d-\d\d$", text("CHANGELOG.md")), f"the changelog has v{version}")
matching = text("docs/matching.md")
for f in names:
    name = next(v for _, k, v in films.lines(films.read(os.path.join(films.FILMS, f))) if k == "NAME")
    check(f"**{name}**" in matching, f"docs/matching.md says what {name} was matched to")
for w in {*films.WORDS, *films.ONE_OF, *films.NUMBERS, *films.CURVES}:
    check(f"`{w}`" in text("docs/recipes.md"), f"docs/recipes.md explains {w}")
if git("rev-parse", "-q", "--verify", f"refs/tags/v{version}").returncode == 0:
    check(git("diff", "--quiet", f"v{version}", "--", "films").returncode == 0, f"v{version} is out already: films that differ need a new VERSION")
for page in ["README.md", *("docs/" + p for p in os.listdir(os.path.join(ROOT, "docs")) if p.endswith(".md"))]:
    for link in re.findall(r"\]\(([^)#]+)", text(page)):
        check("://" in link or os.path.exists(os.path.join(ROOT, os.path.dirname(page), link)), f"{page}: {link}")
for camera in sys.argv[1:]:
    for f in ("films.py", "release.py"):
        there = os.path.join(camera, "tools", f)
        check(os.path.exists(there) and films.read(there) == films.read(os.path.join(ROOT, "camera", f)), f"{there} is not camera/{f}")

print(f"{len(names)} films, version {version}: " + (f"{len(bad)} things are wrong" if bad else "all in order"))
sys.exit(bool(bad))
