# Working on Filmback's films

**The goal:** each film as people remember it, built on what the real one does: its color and cross sensitivities, tones, grain and halation. Every film with a character of its own, and the same on every camera.

**Work on any camera, or a new one: `docs/standard.md`** says how every Filmback repository looks, feels and works. `python3 tools/standard.py ../filmback-5dc ../filmback-eosr` checks it; run it after a change to that page or to a camera's docs.

For films, read `docs/decisions.md` and `docs/matching.md` first, and **`docs/new-film.md` before you add or change a color film.** Films are changed here and nowhere else; the cameras' tests fail on a film that was changed there.

## Rules

- **A color film is made by the rules in `docs/new-film.md`,** with `match/match.py`, never by hand in `films/`. **The strength is 1x for every film, on every camera, new ones too:** the chemistry as calculated, never exaggerated. No card has a `strength` of its own. Adam's word, 2026-12-30; it was 1.5 before.
- `kinds` in `match/films.json` is fixed. A new film isn't added to it, or all the others would change.
- From spektrafilm and Film Lab only data, never a program.
- A changed film needs evidence, and a line in `docs/matching.md` that says what it was matched to and how sure that is. Never call something measured that was fitted by eye.
- **Tri-X 400 is Adam's own recipe.** Don't change it without asking him.
- **Adam sees examples before a changed film is pushed,** to here or to a camera: the same photos, before and after. Nothing goes out until he has said yes. His word, 2026-12-27.
- One recipe for all cameras. No exception for one camera.
- **The Film Lab (`lab/`) is one page for all cameras.** It runs the cameras' own engines, built in their repositories; `lab/cameras.json` says which commits. A raw's print is its camera's, dot for dot. No packages, no build tools but clang, no uploads. It opens with *Develop photos*, the cat is the first sample, and one film's print fades straight into the next one's. Look at it on a desk and on a phone after a change. It is online since 2026-12-27; `pages.yml`, started by hand, puts up a new one. A film that Adam hasn't seen doesn't go there either.
- What the page says about a camera is true for the Filmback that people have on it: the release, or "the next Filmback".
- No engine code in here. What a recipe can't say yet: `docs/recipes.md`, *A new word*.
- No scans or photos of other people, unless they are free to use and it says why. Numbers taken from a data sheet or a scan are fine, with a link.
- Recipes are CC BY-SA 4.0, programs GPL.
- `films/SHIPPED.TXT` only grows. The card scripts tell from it which films people have made their own.

## A change

    make look CAMERAS="../filmback-5dc ../filmback-eosr"     # after make host in each
    make test
    make match       # after a change to match/ or to a color film: do the rules still give the recipes?
    make test-lab    # after a change to lab/, or when a camera's engine is taken over: lab/cameras.py take

Then a new `VERSION` with its section in `CHANGELOG.md`, on `main`. Every camera's `films.yml` finds it within a week; start it by hand to have the pull requests at once. In the changelog, keep each paragraph and each bullet on one line.

`camera/films.py` is the master of the cameras' `tools/films.py`. `make test CAMERAS=...` says if a copy is behind.
