#!/usr/bin/env python3
"""look.py - what the films look like, measured on every camera there is.

    look.py ../filmback-5dc ../filmback-eosr     writes films/look anew, and notes new versions of films in
                                                 films/SHIPPED.TXT, for the card scripts
    look.py                                      only compares the films with each other

Give it a folder of every camera's repository, with its programs built (make host). Each develops the 192
patches with the films from here. What gets written is the middle of all cameras, so that no camera is the
one that is right.

GPL-2.0-or-later. Part of Filmback.
"""
import itertools
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "camera"))
import films  # noqa: E402

import numpy as np  # noqa: E402

FILMS = films.FILMS
NEAR = 1.5          # two films closer than this are hard to tell apart


def main(cameras):
    order = films.read(os.path.join(FILMS, "ORDER.TXT")).decode().split()
    if cameras:
        seen = {}
        for c in cameras:
            with tempfile.TemporaryDirectory() as t:
                subprocess.run([sys.executable, os.path.join(c, "tools", "films.py"), "measure", t], env={**os.environ, "FILMS": FILMS}, check=True)
                seen[c] = {f: np.array([[float(x) for x in r.split(",")] for r in films.read(os.path.join(t, f[:-4] + ".CSV")).decode().split()]) for f in order}
        for a, b in itertools.combinations(cameras, 2):
            print(f"{os.path.basename(a.rstrip('/'))} and {os.path.basename(b.rstrip('/'))}:")
            for f in order:
                d = films.distance(seen[a][f], seen[b][f])
                print(f"  {f:12} mean {d.mean():.2f}   95 of 100 under {np.percentile(d, 95):.2f}   worst {d.max():.2f}   the second is {np.mean(seen[b][f][:, 0] - seen[a][f][:, 0]):+.2f} lighter")
        for old in os.listdir(os.path.join(FILMS, "look")):
            if old != "PATCHES.CSV":
                os.remove(os.path.join(FILMS, "look", old))
        for f in order:
            text = films.read(os.path.join(FILMS, f))
            with open(os.path.join(FILMS, "look", f[:-4] + ".CSV"), "w") as out:
                out.write(f"# {films.look_of(text)} CIE Lab of each patch\n" + "".join("%.2f,%.2f,%.2f\n" % tuple(x) for x in np.mean([s[f] for s in seen.values()], 0)))
        shipped = set(films.read(os.path.join(FILMS, "SHIPPED.TXT")).decode().splitlines())
        shipped |= {films.cksum(films.read(os.path.join(FILMS, f))) + " " + f for f in [*order, "ORDER.TXT"]}
        with open(os.path.join(FILMS, "SHIPPED.TXT"), "w") as out:
            out.write("".join(x + "\n" for x in sorted(shipped, key=lambda x: (x.split()[2], int(x.split()[0])))))
    print("Films that are hard to tell apart:")
    near = 0
    for a, b in itertools.combinations(order, 2):
        d = films.distance(films.colors(FILMS, a)[1], films.colors(FILMS, b)[1]).mean()
        if d < NEAR:
            near += 1
            print(f"  {a} and {b}: {d:.2f}")
    if not near:
        print("  none")


if __name__ == "__main__":
    if sys.argv[1:2] in (["-h"], ["--help"]):
        print(__doc__.strip())
    else:
        main(sys.argv[1:])
