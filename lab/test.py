#!/usr/bin/env python3
"""test.py - does the Film Lab make the same prints as the cameras? Its engines and its
cameras are Filmback's own, built for the browser. Each camera's fbdev stands in for it: its
own tests hold those two together.

    lab/test.py [--pinned] [REPOSITORY-5DC REPOSITORY-EOSR]

Needs both cameras' repositories beside this one, with `make host lab` and their test raws;
clang and node. With --pinned, what lab/cameras.py fetch got. Playwright for the browser:
without it that part is left out, except where CI is set.
GPL-2.0-or-later. Part of Filmback.
"""
import glob
import os
import re
import subprocess
import sys
import zipfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
PINNED = "--pinned" in sys.argv
FIVE, R = [a for a in sys.argv[1:] if a[0] != "-"] or [os.path.join(ROOT, *p) for p in ((("build", "cameras", "5dc"), ("build", "cameras", "eosr")) if PINNED else (("..", "filmback-5dc"), ("..", "filmback-eosr")))]
BUILD = os.path.join(ROOT, "build")
SITE = os.path.join(BUILD, "site")
TEST = os.path.join(HERE, "test.mjs")
bad = done = 0


def check(ok, name, more=""):
    global bad, done
    done += 1
    if not ok:
        bad += 1
        print("  FAILED:", name, more)


def run(*args):
    return subprocess.run([str(a) for a in args], capture_output=True, text=True)


def scan(b):
    """The picture in a JPEG: from the start of its scan on. In front of it are the notes."""
    return b[b.rindex(b"\xff\xda"):]


r = run("sh", os.path.join(HERE, "build.sh"), SITE, *["--pinned"] * PINNED)
check(r.returncode == 0, "the page builds", r.stdout + r.stderr[-800:])
if bad:
    sys.exit(1)
films = sorted(glob.glob(os.path.join(ROOT, "films/*.FLM")))
raws = {"5dc": sorted(glob.glob(f"{FIVE}/build/photos/s*.cr2")) + [f"{FIVE}/build/photos/full.cr2"], "eosr": sorted(glob.glob(f"{R}/build/raws/t*.CR3")) + [f"{R}/build/raws/big.CR3"]}
fbdev = {"5dc": f"{FIVE}/build/fbdev", "eosr": f"{R}/build/fbdev"}


def same(job):
    """Both make a print. extra: brightness, white balance, evened out, date, size."""
    camera, i, film, photo, extra = job
    out = os.path.join(BUILD, f"lab-{camera}{i}.jpg")
    ev, wb, even, stamp, size = extra
    flags = ["--ev", str(ev / 100), "--stamp", str(stamp)] + ["--wb", "film"] * wb + ["--auto"] * even + [[], ["--phone"], ["--half"]][size]
    subprocess.run([fbdev[camera], film, photo, out, "--seed", str(i + 1)] + flags, check=True, capture_output=True)
    r = run("node", TEST, "print", SITE, camera, photo, film, out, i + 1, *extra)
    os.remove(out)
    return r.returncode == 0, f"{camera}, {os.path.basename(film)}, {os.path.basename(photo)}, {extra}: the same print, dot for dot", r.stdout + r.stderr[-400:]


jobs = []
for camera, photos in raws.items():
    small, full = photos[:-1], photos[-1]
    sizes = camera == "eosr"          # full, phone and half
    jobs += [(camera, i, film, small[i % len(small)], (0, 0, 0, 0, i % 3 if sizes else 0)) for i, film in enumerate(films)] + [(camera, 50, films[0], full, (0,) * 5)]
    jobs += [(camera, 60 + i, films[i * 3], small[i], extra) for i, extra in enumerate([(33, 0, 0, 1, 0), (-100, 1, 0, 2, 0), (0, 0, 1, 3, int(sizes)), (66, 1, 1, 0, 0)])]
with ThreadPoolExecutor(4) as pool:
    for result in pool.map(same, jobs):
        check(*result)

out = os.path.join(BUILD, "lab.jpg")
subprocess.run([fbdev["eosr"], films[0], raws["eosr"][0], out], check=True, capture_output=True)
r = run("node", TEST, "page", SITE, raws["5dc"][-1], raws["eosr"][0], out)
check(r.returncode == 0, "the page's own parts", r.stdout + r.stderr[-800:])
with zipfile.ZipFile(os.path.join(BUILD, "web.zip")) as z:
    check(z.testzip() is None and z.namelist() == ["Gold 200/IMG_0000.JPG", "Gold 200/IMG_0001.JPG"] and z.read("Gold 200/IMG_0001.JPG") == b"two and more", "a zip that others can read")

# and used like a person does, where there is a browser
r = run("node", os.path.join(HERE, "ui.cjs"), SITE, *raws["eosr"][:3], raws["5dc"][0])
if r.returncode == 77:
    check(not os.environ.get("CI"), "there is no playwright, and here the page has to be tried")
    print("lab: the page was not tried in a browser, there is no playwright")
else:
    check(r.returncode == 0, "the page in a browser", r.stdout + r.stderr[-1200:])
    if r.returncode == 0:
        with zipfile.ZipFile(os.path.join(BUILD, "roll.zip")) as z:
            check(z.testzip() is None and len(z.namelist()) == 3, "a roll from the page", z.namelist())
        # what the camera on the page has made is what the camera in the hand makes
        at = glob.glob(f"{SITE}/cameras/eosr-*/raw")[0]
        with zipfile.ZipFile(os.path.join(BUILD, "camera.zip")) as z:
            names = sorted(z.namelist())
            check(z.testzip() is None and len(names) == 3, "three prints from the camera on the page", names)
            for name, photo in zip(names, ("dunes", "hall", "flowers")):
                key = 1000000 + int(re.search(r"(\d{4})\.JPG$", name).group(1))
                subprocess.run([fbdev["eosr"], os.path.join(BUILD, "own.flm"), f"{at}/{photo}.CR3", out, "--seed", str(key)], check=True, capture_output=True)
                check(scan(z.read(name)) == scan(open(out, "rb").read()), f"{name}, {photo}: as the camera makes it, dot for dot")

listed = open(SITE + "/films/list.txt").read().split()
check(sorted(x for x in listed if x.endswith(".FLM")) == [os.path.basename(f) for f in films], "every film is on its shelf", listed)
page, script = open(SITE + "/index.html").read(), open(SITE + "/lab.js").read()
wanted = set(re.findall(r'\$\("([\w-]+)"\)', script)) - {"all"}
made = {"same", "set-like", "set-size"}      # by the page itself
missing = [x for x in wanted - made if f'id="{x}"' not in page]
check(not missing, "everything that the page asks for is there", missing)
for name in re.findall(r'\["(\w+)", "', script.partition("SAMPLES = ")[2].partition(";")[0]):
    check(os.path.exists(f"{SITE}/photos/{name}.jpg") and os.path.exists(f"{SITE}/photos/small/{name}.jpg"), f"the sample {name} is there")
print(f"lab: {done} checks, all is well" if not bad else f"lab: {bad} of {done} failed")
sys.exit(bad > 0)
