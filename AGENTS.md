# Working on Filmback's films

**The goal:** each film as close as possible to the real one, its colors, tones, grain and halation, and the same on every camera.

Read `docs/decisions.md` and `docs/matching.md` first. Films are changed here and nowhere else; the cameras' tests fail on a film that was changed there.

## Rules

- A changed film needs evidence, and a line in `docs/matching.md` that says what it was matched to and how sure that is. Never call something measured that was fitted by eye.
- **Tri-X 400 is Adam's own recipe.** Don't change it without asking him.
- One recipe for all cameras. No exception for one camera.
- No engine code in here. What a recipe can't say yet: `docs/recipes.md`, *A new word*.
- No scans or photos of other people, unless they are free to use and it says why. Numbers taken from a data sheet or a scan are fine, with a link.
- Recipes are CC BY-SA 4.0, programs GPL.
- `films/SHIPPED.TXT` only grows. The card scripts tell from it which films people have made their own.

## A change

    make look CAMERAS="../filmback-5dc ../filmback-eosr"     # after make host in each
    make test

Then a new `VERSION` with its section in `CHANGELOG.md`, on `main`. Every camera's `films.yml` finds it within a week; start it by hand to have the pull requests at once. In the changelog, keep each paragraph and each bullet on one line.

`camera/films.py` is the master of the cameras' `tools/films.py`. `make test CAMERAS=...` says if a copy is behind.
