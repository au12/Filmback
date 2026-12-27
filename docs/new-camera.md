# A new camera

What a camera's repository needs, to have its films from here:

1. **A program that develops on a computer,** `build/fbdev FILM RAW PRINT --no-grain --no-glow`, with the camera's own engine, and one that makes a raw of that camera out of a picture.
2. **`tools/chart.py`:** how to make a raw of color patches, and how to develop it. Copy one from another camera; it is about thirty lines.
3. **`tools/films.py`,** a copy of [`camera/films.py`](../camera/films.py). Then `python3 tools/films.py update` fetches the films.
4. **In `make test`:** `python3 tools/films.py test`. It fails if somebody changed a film there, if the engine doesn't know a word of a recipe, or if a film looks different from the other cameras'.
5. **`.github/workflows/films.yml`,** which looks for new films every week and opens a pull request. Copy it from another camera. In that repository's settings, under Actions, General, *Allow GitHub Actions to create and approve pull requests* has to be on.
6. **The card script** gets `films/SHIPPED.TXT` as `films-known.txt`: every version of a film that ever went out. A film on a card that isn't in there is somebody's own, and stays.
7. **`make lab`,** which builds what it brings to the [Film Lab](film-lab.md#how-it-is-made): its engine for the browser, a few words about it, and its screen. Then a line in `lab/cameras.json`.

The workflow only ever takes recipes and colors from here, never a program. `camera/films.py` is copied by hand.
