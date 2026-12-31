# A new camera

What a camera's repository needs, to have its films from here:

1. **A program that develops on a computer,** `build/fbdev FILM RAW PRINT --no-grain --no-glow`, with the camera's own engine, and one that makes a raw of that camera out of a picture.
2. **`tools/chart.py`:** how to make a raw of color patches, and how to develop it. Copy one from another camera; it is about thirty lines.
3. **`tools/films.py`,** a copy of [`camera/films.py`](../camera/films.py). Then `python3 tools/films.py update` fetches the films.
4. **In `make test`:** `python3 tools/films.py test`. It fails if somebody changed a film there, if the engine doesn't know a word of a recipe, or if a film looks different from the other cameras'.
5. **`.github/workflows/films.yml`,** which looks for new films every week and opens a pull request. Copy it from another camera. In that repository's settings, under Actions, General, *Allow GitHub Actions to create and approve pull requests* has to be on.
6. **The card script** gets `films/SHIPPED.TXT` as `films-known.txt`: every version of a film that ever went out. A film on a card that isn't in there is somebody's own, and stays.
7. **`make lab`,** which builds what it brings to the [Film Lab](film-lab.md#how-it-is-made): its engine for the browser, a few words about it, and its screen. Then a line in `lab/cameras.json`.

8. **`tools/release.py`,** a copy of [`camera/release.py`](../camera/release.py), and `.github/workflows/build.yml` from another camera. Below is what they agree on.

The films workflow only ever takes recipes and colors from here, never a program. `camera/films.py` and `camera/release.py` are copied by hand; `make test CAMERAS=...` here says if a copy is behind.

## A release

The same for every camera, so that people and programs find the same things in the same places.

- **When:** a push to `main` whose `VERSION` has a section with a date in `CHANGELOG.md`, `## v0.6.0 — 2026-12-30`, and no tag yet. Without a date nothing is published. Every release is a full one, also with a 0 in front. Adam decided that on 2026-12-30.
- **What:** one zip, `Filmback-5DC-0.6.0.zip`, and only one, so that nobody takes the wrong one. It is the one that the tests have run on. Only a run started by hand can leave them out (*Publish without the tests*), and only when Adam asks for that release. In it is one folder of the same name.
- **`card/`** in it goes on the card as it is: the program, the films, and Magic Lantern where the camera needs it. No settings, except the one that switches Filmback on.
- **Beside it:** `READ-ME-FIRST.txt`, `prepare-card.sh`, `films-known.txt` and the licenses.
- **`card/FILMBACK/VERSION.TXT`** says what it is, whatever the file is called. The camera never reads it. [Magic Lantern Mobile](https://github.com/au12/Magic-Lantern-Mobile) does.

  ```
  Filmback
  version 0.6.0
  camera 5D
  firmware 1.1.1
  films 0.5.0
  source https://github.com/au12/Filmback-5DC <commit>
  ```

  One `key value` a line, plain letters. Whoever reads it passes over keys that it doesn't know. The EOS R has a line `lantern` as well, with the version and the commit of the Magic Lantern in the zip. A zip that somebody only tries has a suffix, `0.6.0-test4`, and is older than `0.6.0`.
- **The films by themselves,** `Filmback-Films-0.5.0.zip`, have `camera any` and no program. Their `VERSION.TXT` lies beside `card/`, so that it can't take the place of the program's.

`release.py about` writes that file and `release.py check` looks into the finished zip, also for what must never be in one: Canon's firmware, photos, or what a camera has written. A new camera gets a line in its `CARDS`. The 5D's zip also has `ml-installer/` beside `card/`: Magic Lantern's own installer for that camera, exactly the one that is known, and never on the card.
