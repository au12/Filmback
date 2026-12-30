# A new film

How a color film gets its recipe, step by step, so that the next one comes out like the ones that are here. Adam chose this look on 2026-12-27, after comparing four versions of 14 films, and set the strength to 1x for all of them on 2026-12-30. **Follow it as it is.** Where it leaves a choice, it says who makes it.

## What we are after

**The film as people remember it, on its real chemistry.** Not a table that copies one lab's scan. Two things, one on top of the other:

1. **The look:** its contrast, its tint, how much color, its grain. What people remember.
2. **The chemistry:** which colors each layer of the real film sees, how far that spills into its neighbors, how the layers hold each other back. It decides what happens to skies, leaves, skin and reds, and it is what makes this film different from the next one.

Of the chemistry, only **what sets a film apart from its kind** goes on top of the look, **at 1x: exactly as strong as calculated.** That is the standard for every film and every camera. What all negatives have in common is left out. That is the lesson of v0.2.0: it followed every film's data closely, the films came out alike (4.1 apart on average instead of 5.6), and Adam put the old ones back. With these rules they are 6.3 apart.

## The steps

You need a camera's repository beside this one, with `make host` run in it, and python3 with numpy and pillow.

### 1. Get the film's data

Three curves from the maker's data sheet: what each layer sees (spectral sensitivity), the characteristic curves, the dyes. Look in this order, and write down which it was:

1. [spektrafilm](https://github.com/andreavolpato/spektrafilm) has it: `python3 match/match.py data PROFILE.json fujifilm-c200`. It had Fujicolor C200 and Vision3 50D, 250D and 200T that no recipe uses yet. **Only its data may be used** (CC BY-SA 4.0), none of its program.
2. The maker's data sheet: read the curves off and write a file like those in [`match/data`](../match/data).
3. A curve is missing: take that one from the film's closest relative, and say so in the file. Velvia 50 has its dyes from Velvia 100.
4. There is no data at all: take the relative's, and don't promise chemistry. In [Matching](matching.md) the film is *by hand*.

A film that turns colors into other colors on purpose (infrared, LomoChrome) doesn't fit these rules. Say so, and talk to Adam first. Aerochrome and HIE Infrared were made by hand that way: [Matching](matching.md#the-14-films-of-v040).

### 2. Write down what people remember

Before you look at any picture of ours. Three to five things that people who shot the film say about it, each with a link. For each one: is it about tones, tint, how much color, or one color? This list settles every argument later on.

### 3. Fill in the card

A small file, for a try. Later it goes into [`match/films.json`](../match/films.json).

    {"data": "fujifilm-c200", "hold": 0.55, "tones": {"SUPERIA4": 1, "GOLD200": 1}, "color": 0.95,
     "words": {"NAME": "Fujicolor C200", "MAKER": "Fujifilm", "ISO": 200, "KIND": "NEGATIVE", "WB": "DAYLIGHT",
               "HALATION": "24 230 26", "HAL_TINT": "255 96 50", "GRAIN": 22, "GRAIN_SIZE": 36, "SHARP": 32}}

| | |
|---|---|
| `tones` | Whose contrast and tint it has: one film, or a mix of two with shares. Choose by the list from step 2 and the table below |
| `color` | How much color, against *Plain*. From the table below |
| `hold` | How strongly its layers hold each other back. No maker publishes it. Take the closest relative's from `films.json`: portrait films .6 to .8, everyday films .55 to 1, vivid ones .95, slides 1 |
| `light` | `"TUNGSTEN"` for movie film made for lamps. Left out for daylight |
| `strength` | Leave it out. It is **1x** for every film, and no film gets one of its own |
| `keep_color` | Only for step 5 |
| `words` | Everything else of the recipe, as in [Recipes](recipes.md) |

These are the looks to choose from, softest first. *Shadows* is how light a gray two stops below middle comes out, 0 to 100: large is soft.

| Film | Shadows | Tint: shadows, lights | Color | Grain, its size | Halation | Sharp |
|---|---|---|---|---|---|---|
| Pro 400H | 29 | a little green, neutral | .86 | 18, 32 | 16 236 26 | 28 |
| Vision3 500T | 28 | cool, warm | .85 | 22, 38 | 18 234 26 | 26 |
| Portra 400 | 26 | neutral, warm | .98 | 17, 34 | 18 234 26 | 28 |
| Portra 160 | 25 | neutral, neutral | .94 | 12, 26 | 14 236 26 | 28 |
| CineStill 800T | 22 | cool, warm | 1.03 | 27, 42 | 300 150 26 | 28 |
| Portra 800 | 21 | neutral, warm | 1.07 | 24, 42 | 24 230 26 | 28 |
| Gold 200 | 21 | warm, warm | .99 | 21, 36 | 24 230 26 | 32 |
| Superia 400 | 20 | green, warm | 1.01 | 25, 40 | 22 232 26 | 32 |
| UltraMax 400 | 19 | neutral, warm | 1.13 | 25, 40 | 24 230 26 | 34 |
| Provia 100F | 14 | cool, neutral | 1.11 | 11, 16 | none | 42 |
| Ektachrome E100 | 14 | cool, neutral | 1.09 | 11, 16 | none | 42 |
| Ektar 100 | 14 | cool, neutral | 1.09 | 10, 18 | none | 42 |
| Kodachrome 64 | 12 | neutral, warm | 1.06 | 14, 18 | none | 44 |
| Velvia 50 | 9 | cool, neutral | 1.26 | 11, 16 | none | 44 |

**Grain:** put the film between its neighbors here by the maker's figure (print grain index, or RMS granularity). Without one, by speed and age. **Halation:** none for slides and for the finest negatives, 14 to 18 for professional negatives, 22 to 24 for everyday ones, 300 with a threshold of 150 only for movie film without its black backing.

### 4. Let the rules make it

    python3 match/match.py trial C200.json --to .

The program then does this, and nothing by eye:

1. **The usual look of its kind,** negative or slide: the middle of the looks in [`match/look`](../match/look), brought to the tones and the amount of color on the card.
2. **What sets the film apart:** 160 colors go through the film's data, with its tones taken out, and through the data of every film of its kind. The difference from the middle is what is its own. The list of each kind is fixed in `films.json`. A new film isn't added to it, so no film changes because another one came.
3. **That difference goes on top of the look at 1x,** as calculated. Skin moves only a bit more than half as far, grays not at all. No color gets more than 1.4 times or less than 0.7 times as strong, turns more than 16 degrees, or gets more than 5 of 100 lighter or darker.
4. **A recipe that does it,** fitted with the camera's own engine at three exposures: `LAYERS` straight from the data, then `MIX`, the hues and `SAT`. The curves stay as the card says.

### 5. Check it

- **It is itself.** The program names the nearest films. Under **2.5** from any of them is too close: look for the mistake in the card first, most often in `tones` or `color`. If the real films are that much alike, tell Adam that he would get the same film twice. Portra 160 and Portra 400 are the one exception, 2.4 apart: two sisters in real life too. `SISTERS` in `match.py` names them.
- **It is what people remember.** Go through the list from step 2 with the pictures. Where the chemistry pushes against it, **memory wins:** `keep_color` gives back a part of the color that the chemistry takes away, .5 for half, 1 if the number behind it is a guess anyway. Superia 400 and Provia 100F have it. Give the reason in `why`. Don't make up a change that neither the data nor the list asks for.
- **Nothing breaks.** Lamps, deep blue light and strong reds keep their shape. Faces of every color look healthy.

### 6. Show Adam

**Nothing is pushed before he says yes,** to here or to a camera. He gets the same photos in both versions, side by side or to switch between: before the chemistry, and with it at 1x. At least one with an animal or a face, a sky with leaves, something red, and a lamp at night if the film glows.

    python3 match/match.py show pictures C200.json --raws A.CR2 B.CR2

If the chemistry is hard to see at 1x, that is how the film is: don't make it stronger. Say what is data, what is a guess and what is taste.

### 7. Put it on the shelf

The card into `match/films.json`, the recipe into `films/`, its place into `films/ORDER.TXT`, a line in [Matching](matching.md), the cartridge as in [Decisions](decisions.md). Then `make look`, `make test`, `make match`, a new `VERSION`.

## Can the rules be trusted?

`python3 match/match.py blind` makes each of the 14 films as if it were new. The program gets its data, its tones and how much color it has; its own colors are hidden. The result is **1.7** from the recipe that Adam chose, on average, and two different films are 6.4 apart. Thirteen of the 14 come out nearest to themselves. UltraMax 400 doesn't: 3.0 from itself, and nearer to Portra 800. Its look has always been stronger than its data says.

What this can't tell: whether the card is right. Tones, tint and amount of color come from what people say, and that is where a new film can go wrong.

## Changing a film that is here

The look before the chemistry is in `match/look`, unchanged since v0.1. To change the look, change that file. To change the chemistry, change the card. Then `python3 match/match.py make FILM --to films`, never by hand in `films/`: `make match` compares. Steps 5 and 6 hold as well.

## Black and white

These films have no such card. The black and white recipes are as they were before. For a new one, the same idea holds:

1. The look from what people remember: curve and grain from the closest relatives.
2. `BW` from what the film sees. Panchromatic films are much alike, so take what sets it apart from the others at 1x, as above: a film that sees less red gets darker lips and lighter skies than its neighbors.
3. Steps 5 to 7. Tell Adam that these rules haven't been tried on black and white.

Tri-X 400 is Adam's own and stays out of all this.
