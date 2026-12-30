#!/usr/bin/env python3
"""match.py - makes a color film's recipe: the look people remember, with the real film's chemistry underneath.

    match.py make FILM [--strength 1] [--to DIR]     writes the recipe
    match.py trial CARD.json [--to DIR]                the same for a film that isn't in films.json yet
    match.py test                 do the rules still give the recipes in films/, and is every film itself?
    match.py blind                makes every film as if it were new, and says how close the rules come
    match.py data PROFILE.json NAME                    takes a film's numbers over from spektrafilm: data/NAME.json
    match.py show DIR FILM ... --raws RAW ...          pictures: before and after the chemistry

The camera's own engine does the developing: CAMERA=../filmback-5dc, where `make host` has been run.
What each step does and why: docs/new-film.md. The rules are what Adam chose on 2026-12-27, the strength of 1x on 2026-12-30.

GPL-2.0-or-later. Part of Filmback.
"""
import argparse
import ctypes
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(ROOT, "camera")]
import film as F  # noqa: E402
import films  # noqa: E402

CAMERA = os.environ.get("CAMERA", os.path.join(ROOT, "..", "filmback-5dc"))

# ---------------------------------------------------------------- the rules
STRENGTH = 1.0                  # how much of what sets a film apart goes on top of its look: 1 is as calculated. The standard for every film
MOST = {"color": .35, "turn": 16., "light": 5.}     # no color moves further: e^.35 times as much, 16 degrees, 5 of 100 in lightness
SKIN = .45                      # skin moves that much less than everything else
FAINT = 14.                     # below this much color a change fades out, so that grays stay gray
EXPOSURES = (-2., -.5, .7)      # stops around normal that a recipe is fitted at
APART = 2.5                     # no two films may be closer than that, on average over the patches
SISTERS = {frozenset(("PORTR160", "PORTR400")): 2.2}   # but these two are close in real life too: 2.4 apart at 1x
ITSELF = 3.5                    # a remade film may be this far from its recipe, at most, when the rules are tried blind

# ---------------------------------------------------------------- the engine
_library = None


def engine(text, light):
    global _library
    if _library is None:
        where, out = os.path.join(CAMERA, "engine"), os.path.join(tempfile.mkdtemp(), "engine.so")
        subprocess.run([os.environ.get("CC", "cc"), "-O2", "-w", "-shared", "-fPIC", "-ffunction-sections", "-fdata-sections", "-I" + where, "-o", out,
                        os.path.join(HERE, "engine.c"), os.path.join(where, "film.c"), os.path.join(where, "grain.c"), "-lm", "-Wl,--gc-sections"], check=True)
        _library = ctypes.CDLL(out)
    b, i = text.encode(), np.ascontiguousarray(light, np.float32)
    o, p = np.empty_like(i), lambda a: a.ctypes.data_as(ctypes.c_void_p)
    line = _library.film_colors(b, len(b), p(i), len(i), p(o))
    if line:
        raise ValueError(f"line {line} of the recipe")
    return o


def lab(rgb):
    v = np.clip(rgb, 0, 255) / 255
    v = np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055)**2.4) @ F.RGB2XYZ.T / F.WHITE
    f = np.where(v > .008856, np.cbrt(v), 7.787 * v + 16 / 116)
    return np.stack([116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)


def lch(v):
    return np.stack([v[:, 0], np.hypot(v[:, 1], v[:, 2]), np.degrees(np.arctan2(v[:, 2], v[:, 1])) % 360], 1)


def from_lch(light, color, hue):
    return np.stack([light, color * np.cos(np.radians(hue)), color * np.sin(np.radians(hue))], 1)


def turn(a, b):
    return (a - b + 180) % 360 - 180


def develop(text, light):
    return lab(engine(text, light))


# ---------------------------------------------------------------- recipes

def read(path):
    with open(path, encoding="ascii") as f:
        return f.read()


def get(text, word):
    return next(([float(x) for x in v.split()] for _, k, v in films.lines(text.encode()) if k == word), None)


def put(text, word, numbers, before=None):
    line = f"{word:<11} " + " ".join(f"{round(x):4d}" for x in numbers)
    if word.startswith("CURVE"):
        line = f"{word:<11}" + "  ".join(f"{round(x)} {round(y)}" for x, y in zip(numbers[::2], numbers[1::2]))
    rows = text.rstrip("\n").split("\n")
    at = next((i for i, r in enumerate(rows) if r.split()[:1] == [word]), None)
    if at is not None:
        rows[at] = line
    else:
        rows.insert(next((i for i, r in enumerate(rows) if before and r.split()[:1] == [before]), len(rows)), line)
    return "\n".join(rows) + "\n"


with open(os.path.join(HERE, "films.json"), encoding="utf-8") as _f:
    _all = json.load(_f)
CARDS, KINDS = _all["films"], _all["kinds"]
NAMES, THINGS, WEIGHT = F.patches()
PLAIN = read(os.path.join(films.FILMS, "PLAIN.FLM"))
GRAYS = np.repeat(F.MIDDLE * 2.**np.arange(-9, 5.01, .125)[:, None], 3, 1).astype(np.float32)
_seen = {}


def look(name):
    """The look before any chemistry."""
    return read(os.path.join(HERE, "look", name + ".FLM"))


def average(a, b, weight=WEIGHT):
    d = films.distance(a, b)
    return float(np.average(d, weights=np.resize(weight, len(d))))


# ---------------------------------------------------------------- step 1: what the real film does to colors

def chemistry(card):
    """How the film's color differs from a camera without faults, on a plain print: how much more color (as a logarithm),
    turned by how many degrees, how much lighter. For every patch."""
    key = card["data"], card["hold"], card.get("light")
    if key not in _seen:
        light = F.LIGHT[card.get("light", "DAYLIGHT")]
        got = lch(develop(PLAIN, F.Film(card["data"], card["hold"]).colors(THINGS, light)))
        true = lch(develop(PLAIN, F.camera(THINGS, F.LIGHT["DAYLIGHT"])))       # the same for all, so that films compare with each other
        _seen[key] = np.stack([np.log((got[:, 1] + 4) / (true[:, 1] + 4)), turn(got[:, 2], true[:, 2]), got[:, 0] - true[:, 0]])
    return _seen[key]


def kind_of(card):
    return "negative" if F.Film(card["data"]).negative else "slide"


def apart(card):
    """What sets the film apart from its kind. The kind is a fixed list, so a new film changes nothing for the others."""
    color, hue, light = chemistry(card) - np.mean([chemistry(CARDS[n]) for n in KINDS[kind_of(card)]], 0)
    return np.where(color < 0, color * (1 - card.get("keep_color", 0)), color), hue, light


# ---------------------------------------------------------------- step 2: the look that people remember

def tones(texts, shares):
    """The gray scale between those films: lightness and tint."""
    return sum(s * develop(t, GRAYS) for t, s in zip(texts, shares)) / sum(shares)


def amount(colors, plain):
    a, b = lch(colors)[:, 1], lch(plain)[:, 1]
    return float(np.median(a[b > 12] / b[b > 12]))


def usual(card, light, without=None):
    """The middle look of the film's kind, in the tones and with as much color as its card says."""
    texts = [look(n) for n in card["tones"]]
    own, plain = tones(texts, list(card["tones"].values())), develop(PLAIN, light)
    out = []
    for n in KINDS[kind_of(card)]:
        if n == without:
            continue
        got, grays = develop(look(n), light), develop(look(n), GRAYS)
        rising = np.maximum.accumulate(grays[:, 0] + 1e-5 * np.arange(len(grays)))
        at = lambda table, i: np.interp(got[:, 0], rising, table[:, i])
        more = card["color"] / amount(got, plain)
        out.append(np.stack([at(own, 0)] + [(got[:, i] - at(grays, i)) * more + at(own, i) for i in (1, 2)], 1))
    return np.mean(out, 0)


# ---------------------------------------------------------------- step 3: both together

def together(before, card, strength):
    """The look, and on top of it what sets the film apart, as strong as wanted."""
    color, hue, light = (np.tile(v, len(before) // len(THINGS)) for v in apart(card))
    plain = np.tile(lch(develop(PLAIN, F.camera(THINGS, F.LIGHT["DAYLIGHT"]))), (len(before) // len(THINGS), 1))
    skin = np.exp(-.5 * (turn(plain[:, 2], 52) / 20)**2) * np.clip((plain[:, 1] - 8) / 8, 0, 1) * np.exp(-.5 * (np.maximum(plain[:, 1] - 38, 0) / 14)**2)
    v = lch(before)
    much = strength * (1 - SKIN * skin)
    fades = np.clip(v[:, 1] / FAINT, 0, 1)
    limit = lambda x, most: np.clip(x * much, -most, most)
    return from_lch(v[:, 0] + limit(light, MOST["light"]), v[:, 1] * np.exp(limit(color, MOST["color"]) * fades), v[:, 2] + limit(hue, MOST["turn"]) * fades)


# ---------------------------------------------------------------- step 4: a recipe that does it

def fit(text, words, light, target, weight, rounds=14, near=.012):
    """Moves the numbers of these words until the engine's print is as near to the target as it gets."""
    where = [(w, len(get(text, w))) for w in words]
    begin = np.concatenate([get(text, w) for w in words])
    low, high = (np.concatenate([[films.NUMBERS[w][i]] * n for w, n in where]) for i in (1, 2))
    root, hold = np.sqrt(weight / weight.mean()), near * np.sqrt(len(light) / len(begin)) / 10

    def lay(x):
        t, i = text, 0
        for w, n in where:
            t, i = put(t, w, np.clip(x[i:i + n], low[i:i + n], high[i:i + n])), i + n
        return t
    off = lambda x: np.concatenate([root * films.distance(develop(lay(x), light), target), hold * (x - begin)])
    x, damp = begin, 1.
    v = off(x)
    for _ in range(rounds):
        slope = np.stack([(off(x + 2 * d) - off(x - 2 * d)) / 4 for d in np.eye(len(x))], 1)
        for _ in range(6):
            square = slope.T @ slope
            y = np.round(x + np.clip(np.linalg.solve(square + damp * np.diag(np.diag(square) + 1e-3), -slope.T @ v), -15, 15))
            u = off(y)
            if u @ u < v @ v - 1e-6:
                x, v, damp = y, u, max(damp / 4, 1e-4)
                break
            damp *= 4
        else:
            break
    return lay(x)


def make(card, before=None, strength=None, without=None):
    """The recipe. before: the look to begin with, a recipe; without it, the usual look of the kind."""
    strength = card.get("strength", STRENGTH) if strength is None else strength
    day = F.LIGHT[card.get("light", "DAYLIGHT")]
    light = np.concatenate([F.camera(THINGS, day, e) for e in EXPOSURES])
    text, gray = before, GRAYS[24:97:4]
    if before is None:
        family = {n: 1 for n in KINDS[kind_of(card)] if n != without}
        text = "\n".join(r for r in look(next(iter(family))).split("\n") if r.split()[:1] and r.split()[0] in SHARED) + "\n"
        for shares, some in ((card["tones"], ("CURVE_R", "CURVE_G", "CURVE_B", "FADE")), (family, ("MIX", "SAT", "HUE_SAT", "HUE_ROT", "HUE_LUM"))):
            for w in some:
                text = put(text, w, sum(s * np.array(get(look(n), w)) for n, s in shares.items()) / sum(shares.values()))
        top = "".join(f"{w:<11}{v}\n" for w, v in card.get("words", {}).items() if w not in AFTER)
        text = f"# {card.get('words', {}).get('NAME', 'A new film')}. How it was matched: docs/films.md. Recipe: CC BY-SA 4.0, see LICENSE.md\n" + top + text
        text += "".join(f"{w:<11}{v}\n" for w, v in card.get("words", {}).items() if w in AFTER)
        start = np.concatenate([usual(card, light, without), develop(text, gray)])
    else:
        start = develop(text, np.concatenate([light, gray]))
    target = np.concatenate([together(start[:len(light)], card, strength), start[len(light):]])
    for w, usually in (("HUE_SAT", 100), ("HUE_ROT", 0), ("HUE_LUM", 100)):
        if get(text, w) is None:
            text = put(text, w, [usually] * 6)
    layers = F.Film(card["data"], card["hold"]).layers(THINGS, day)
    # the look had no layers: begin with a MIX that takes half of their overlap back
    undo = .5 * np.eye(3) + .5 * np.linalg.inv(np.reshape(layers, (3, 3)) / 100)
    mix = np.reshape(get(text, "MIX"), (3, 3)) @ undo
    text = put(put(text, "LAYERS", layers, before="MIX"), "MIX", (100 * mix / mix.sum(1)[:, None]).ravel())
    words = ["MIX", "HUE_SAT", "HUE_ROT", "HUE_LUM"] + (["SAT"] if before is None else [])
    return fit(text, words, np.concatenate([light, gray]), target, np.concatenate([np.tile(WEIGHT, len(EXPOSURES)), np.full(len(gray), 2.)]))


SHARED = "CURVE_R CURVE_G CURVE_B MIX SAT HUE_SAT HUE_ROT HUE_LUM FADE".split()       # what a new film gets from others; the rest is on its card
AFTER = "HALATION HAL_TINT GRAIN GRAIN_SIZE SHARP".split()


def begin_with(name, card):
    return None if "tones" in card else look(name)          # without an old look, the card says what people remember


# ---------------------------------------------------------------- what people run

EVERYDAY = np.concatenate([F.camera(THINGS, F.LIGHT["DAYLIGHT"], e) for e in EXPOSURES])


def shelf():
    return {n: develop(read(os.path.join(films.FILMS, n + ".FLM")), EVERYDAY) for n in CARDS}


def neighbors(colors, others):
    return sorted((average(colors, v), n) for n, v in others.items())


def say(name, text, others):
    new, near = develop(text, EVERYDAY), None
    near = neighbors(new, {n: v for n, v in others.items() if n != name})
    close = [n for d, n in near if d < SISTERS.get(frozenset((name, n)), APART)]
    print(f"{name:9} nearest: " + ", ".join(f"{n} {d:.1f}" for d, n in near[:3]) + (f"   TOO CLOSE to {', '.join(close)}" if close else ""))
    for m in films.mistakes(text.encode()):
        print("         ", m)
    return not close and not films.mistakes(text.encode())


def test():
    good, others = True, shelf()
    for n, card in CARDS.items():
        text = make(card, begin_with(n, card))
        off = average(develop(text, EVERYDAY), others[n])
        good &= off < .3
        print(f"{n:9} the rules give the recipe, {off:.2f} apart" if off < .3 else f"{n:9} WRONG: the rules give something else, {off:.2f} apart")
        good &= say(n, read(os.path.join(films.FILMS, n + ".FLM")), others)
    return good


def blind():
    """Each film as if it were new: its own look is hidden. The rules get its data, whose tones it has and how much color."""
    others, all_off, lost = shelf(), [], []
    plain = develop(PLAIN, EVERYDAY)
    for n, card in CARDS.items():
        if "tones" in card:             # it had no look of its own to compare with
            continue
        own = dict(card, tones={n: 1}, words={"NAME": n}, color=round(amount(develop(look(n), EVERYDAY), plain), 2))
        near = neighbors(develop(make(own, without=n), EVERYDAY), others)
        off = next(d for d, m in near if m == n)
        all_off.append(off)
        lost += [n] * (near[0][1] != n)
        print(f"{n:9} {off:.1f} from its own recipe" + (", and that is the nearest" if near[0][1] == n else f", but {near[0][1]} is nearer, {near[0][0]:.1f}"))
    print(f"on average {np.mean(all_off):.1f}. Two different films are {np.mean([average(others[a], others[b]) for a in others for b in others if a < b]):.1f} apart on average")
    return max(all_off) < ITSELF and len(lost) < 2          # UltraMax may be lost: its look is further from its kind's than its data says


def take_over(path, name):
    """spektrafilm's profiles are JSON; only their data is under CC BY-SA 4.0, and nothing else of it is used. Data sheets
    stop somewhere near 400 and 700 nm. What a dye does beyond isn't nothing: the last value goes on, falling slowly."""
    with open(path, encoding="utf-8") as f:
        whole = json.load(f)
    d = whole["data"]
    if not np.allclose(d["wavelengths"], F.W):
        raise SystemExit("other wavelengths than 380 to 780 nm, every 5")

    def fill(rows):
        rows = np.array(rows, float)
        for c in rows.T:
            known = np.flatnonzero(np.isfinite(c))
            a, z = known[0], known[-1]
            c[a:z + 1] = np.interp(F.W[a:z + 1], F.W[known], c[known])
            c[:a], c[z + 1:] = c[a] * np.exp(-(F.W[a] - F.W[:a]) / 70), c[z] * np.exp(-(F.W[z + 1:] - F.W[z]) / 70)
        return rows
    out = {"film": name, "from": f"spektrafilm by Andrea Volpato, profile {os.path.basename(path)}, CC BY-SA 4.0",
           "type": "negative" if whole["info"]["type"] == "negative" else "slide",
           "log_sensitivity": np.maximum(np.nan_to_num(np.array(d["log_sensitivity"], float), nan=-9.), -9).round(3).tolist(),
           "dyes": fill(d["channel_density"]).round(4).tolist(), "base": fill(np.array(d["base_density"], float)[:, None])[:, 0].round(4).tolist(),
           "log_exposure": np.round(d["log_exposure"], 4).tolist(), "dye_amount": np.nan_to_num(np.array(d["density_curves"], float)).round(4).tolist()}
    with open(os.path.join(F.DATA, name + ".json"), "w", encoding="utf-8") as f:
        f.write("{" + ",\n ".join(json.dumps(k) + ": " + json.dumps(v) for k, v in out.items()) + "}\n")


def show(folder, names, raws, trial=None):
    """One picture a film: a row for each raw; on the left the look before, on the right with its chemistry."""
    from PIL import Image
    os.makedirs(folder, exist_ok=True)
    for n in names:
        card = trial or CARDS[n]
        before = begin_with(n, card)
        steps = [before or make(card, strength=0)] + [make(card, before, s) for s in (STRENGTH,)]
        sheet = Image.new("RGB", (600 * len(steps), 400 * len(raws)))
        with tempfile.TemporaryDirectory() as tmp:
            for i, text in enumerate(steps):
                with open(os.path.join(tmp, "F.FLM"), "w", encoding="ascii") as f:
                    f.write(text)
                for j, raw in enumerate(raws):
                    subprocess.run([os.path.join(CAMERA, "build", "fbdev"), os.path.join(tmp, "F.FLM"), raw, os.path.join(tmp, "p.jpg"), "--seed", "7"], check=True, stdout=subprocess.DEVNULL)
                    sheet.paste(Image.open(os.path.join(tmp, "p.jpg")).convert("RGB").resize((600, 400), Image.LANCZOS), (600 * i, 400 * j))
        sheet.save(os.path.join(folder, n + ".jpg"), quality=90)
        print(os.path.join(folder, n + ".jpg"))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=["make", "trial", "test", "blind", "data", "show"])
    p.add_argument("names", nargs="*")
    p.add_argument("--strength", type=float)
    p.add_argument("--to", default=".")
    p.add_argument("--raws", nargs="+", default=[])
    a = p.parse_args()
    if a.what == "test":
        return test()
    if a.what == "blind":
        return blind()
    if a.what == "data":
        take_over(*a.names)
        return True
    if a.what == "show":
        trial = None
        if a.names[1].endswith(".json"):
            with open(a.names[1], encoding="utf-8") as f:
                trial = json.load(f)
            a.names[1] = os.path.basename(a.names[1])[:-5]
        show(a.names[0], a.names[1:], a.raws, trial)
        return True
    good, others = True, shelf()
    for n in a.names:
        if a.what == "trial":
            with open(n, encoding="utf-8") as f:
                n, card = os.path.basename(n)[:-5], json.load(f)
        else:
            card = CARDS[n]
        text = make(card, begin_with(n, card), a.strength)
        os.makedirs(a.to, exist_ok=True)
        with open(os.path.join(a.to, n + ".FLM"), "w", encoding="ascii") as f:
            f.write(text)
        good &= say(n, text, others)
    return good


if __name__ == "__main__":
    sys.exit(not main())
