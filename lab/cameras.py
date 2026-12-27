#!/usr/bin/env python3
"""cameras.py - the cameras in the Film Lab. Each camera's repository builds what it brings
along, build/lab: `make lab`. This program puts them on the page, and keeps lab/cameras.json,
which says from which commit each of them is when the page goes online.

    cameras.py site SITE            the repositories beside this one, as they are now, onto the page
    cameras.py site SITE --pinned   only the commits in lab/cameras.json. Stops if an engine isn't
                                    the one that was tried here, byte for byte
    cameras.py take [ID]            write down the repositories beside this one, after the tests
    cameras.py fetch                get the pinned commits, into build/cameras, and build them

GPL-2.0-or-later. Part of Filmback.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
PINS = os.path.join(HERE, "cameras.json")
BUILT = os.path.join(ROOT, "build", "cameras")


def say(*args, at):
    return subprocess.run(args, cwd=at, check=True, capture_output=True, text=True).stdout.strip()


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def pins():
    with open(PINS) as f:
        return json.load(f)


def beside(pin):
    return os.path.abspath(os.path.join(ROOT, "..", pin["repository"].split("/")[1].lower()))


def release(at):
    """The released Filmback that makes the same prints as this commit, or None: nothing that
    has to do with prints may have changed since."""
    v = "v" + open(os.path.join(at, "VERSION")).read().strip()
    if subprocess.run(["git", "rev-parse", "-q", "--verify", f"refs/tags/{v}"], cwd=at, capture_output=True).returncode:
        return None
    same = subprocess.run(["git", "diff", "--quiet", v, "--", "engine", "app", "web/lab.c"], cwd=at, capture_output=True)
    return v[1:] if same.returncode == 0 else None


def site(to, pinned):
    out, at = {}, os.path.join(to, "cameras")
    shutil.rmtree(at, ignore_errors=True)
    for name, pin in pins().items():
        repo = os.path.join(BUILT, name) if pinned else beside(pin)
        lab = os.path.join(repo, "build", "lab")
        if not os.path.exists(os.path.join(lab, "engine.wasm")):
            sys.exit(f"{name}: there is no {os.path.normpath(lab)}. Run `make lab` there" + (", or `cameras.py fetch`" if pinned else ""))
        if pinned and sha(os.path.join(lab, "engine.wasm")) != pin["sha256"]:
            sys.exit(f"{name}: this isn't the engine that was tried. {pin['commit'][:7]} should give {pin['sha256'][:12]}")
        with open(os.path.join(lab, "camera.json")) as f:
            camera = json.load(f)
        # a folder's name changes with what is in it, so that a browser never mixes old and new
        stamp = hashlib.sha256("".join(sha(os.path.join(lab, n)) for n in sorted(os.listdir(lab)) if os.path.isfile(os.path.join(lab, n))).encode()).hexdigest()[:8]
        shutil.copytree(lab, os.path.join(at, f"{name}-{stamp}"))
        out[name] = {**camera, "at": f"cameras/{name}-{stamp}/", "release": pin["release"] if pinned else release(repo)}
    with open(os.path.join(to, "cameras.json"), "w") as f:
        json.dump(out, f, indent=1)
    print("cameras:", ", ".join(f"{c['name']} {c['release'] or 'after ' + c['version']}" for c in out.values()))


def take(only):
    all_ = pins()
    for name, pin in all_.items():
        if only and name not in only:
            continue
        repo = beside(pin)
        if say("git", "status", "--porcelain", at=repo):
            sys.exit(f"{name}: commit first, so that everybody gets the same")
        commit = say("git", "rev-parse", "HEAD", at=repo)
        say("git", "fetch", "-q", "origin", "main", at=repo)
        if subprocess.run(["git", "merge-base", "--is-ancestor", commit, "origin/main"], cwd=repo).returncode:
            sys.exit(f"{name}: {commit[:7]} isn't on its main yet")
        say("make", "-s", "lab", at=repo)
        pin.update(commit=commit, sha256=sha(os.path.join(repo, "build/lab/engine.wasm")), release=release(repo))
        print(f"{name}: {commit[:7]}, {pin['release'] or 'not released yet'}")
    with open(PINS, "w") as f:
        json.dump(all_, f, indent=2)
        f.write("\n")


def fetch():
    os.makedirs(BUILT, exist_ok=True)
    for name, pin in pins().items():
        at = os.path.join(BUILT, name)
        if not os.path.exists(at):
            say("git", "init", "-q", at, at=BUILT)
            say("git", "remote", "add", "origin", f"https://github.com/{pin['repository']}.git", at=at)
        say("git", "fetch", "-q", "--depth", "1", "origin", pin["commit"], at=at)
        say("git", "checkout", "-q", "--force", pin["commit"], at=at)
        subprocess.run(["make", "-s", "lab"], cwd=at, check=True)


if __name__ == "__main__":
    what, rest = sys.argv[1] if len(sys.argv) > 1 else "", sys.argv[2:]
    if what == "site" and rest:
        site(rest[0], "--pinned" in rest)
    elif what == "take":
        take(rest)
    elif what == "fetch":
        fetch()
    else:
        sys.exit(__doc__)
