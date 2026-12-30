# Changelog

## v0.5.0 — 2026-12-30

Every film is at 1x strength now: the chemistry of the real film exactly as calculated, no longer exaggerated. Adam decided that, for all films, all cameras and every film to come.

**What you will notice:** 17 color films change a little. The loud ones, Ultra 50, UltraMax 400, Velvia 50 and Ektar 100, are calmer. The quiet ones, Portra 160, Pro 400H and Provia 100F, keep a bit more color. Portra 160 and Portra 400 are closer to each other, 2.9 apart instead of 3.4. Contrast, grays, grain and glow are as before.

### Changed
- **15 color films** go from one and a half times to 1x: Portra 160 and 400, UltraMax 400, Ektar 100, Pro 400H, Superia 400, CineStill 800T, Vision3 500T, Verita 200D, Ultra 50, Phoenix 200, Kodachrome 64, Ektachrome E100, Provia 100F and Velvia 50.
- **Gold 200 and Portra 800** go from twice to 1x.
- **[A new film](https://github.com/au12/Filmback/blob/main/docs/new-film.md)** says 1x, and no film gets a strength of its own any more.

The other 18 haven't changed. They are made by hand or black and white, and never had a strength. Adam's Tri-X 400 is one of them.

## v0.4.0 — 2026-12-27

Fourteen new films, 35 in all. Adam picked them from pictures of 21. The 21 that were here haven't changed.

### Added
- **Everyday color:** ColorPlus 200, Superia 1600, Vista 200, Lomography 800.
- **Color with a will of its own:** Phoenix 200, Ultra 50, CineStill 400D, and Verita 200D, Kodak's new movie film for daylight.
- **Slides:** Kodachrome 200, the grainy one, and Aerochrome, which turns leaves pink.
- **Black and white:** Pan F Plus 50, Ortho Plus 80, Neopan 1600 and HIE Infrared, with glowing leaves and black skies.
- **Cartridges** 26 to 39, after the real ones. A camera has to know them, and have room on its shelf: the next Filmback after 0.5.0 on the EOS 5D, and the first one for the EOS R.

**What to know:** the two infrared films guess. The camera sees nearly no infrared, so what is green glows, leaf or shirt. Verita 200D, Ultra 50 and Phoenix 200 are built on their makers' data, the other eleven by hand from their closest relatives. [Matching](https://github.com/au12/Filmback/blob/main/docs/matching.md) says how each was made.

## v0.3.0 — 2026-12-27

The 14 color films keep the look they had, and get the chemistry of the real film underneath: which colors each of its layers sees, how far that spills into the next one, how the layers hold each other back. What sets a film apart from the others is one and a half times as strong as calculated. Adam chose that from four versions of every film.

**What you will notice:** the films are further apart than ever. Kodachrome's skies lean toward teal, UltraMax is louder, Portra 160 quieter, Velvia's leaves glow. Contrast, grays and grain are as before. So are all black and white films, Adam's Tri-X 400 included.

### Added
- **[A new film](https://github.com/au12/Filmback/blob/main/docs/new-film.md):** the rules by which these recipes were made, step by step, so that the next film comes out the same way.
- **`match/`,** the program that follows those rules, with the film data it needs. `make match` checks that it still gives the recipes in `films/`.

### Changed
- **14 color films.** They use the word `LAYERS`. A camera has to know it: Filmback after 0.5.0 on the EOS 5D and after 0.1.0 on the EOS R.
- **Gold 200 and Portra 800** have twice the calculated strength, because one and a half times is hard to see there.

## v0.2.1 — 2026-12-27

The films from before v0.2.0 are back, number for number. Adam compared both and likes the old ones better: in v0.2.0 the films had become too much alike. No camera ever used v0.2.0.

`LAYERS` stays as a word for recipes. No film uses it at the moment.

## v0.2.0 — 2026-12-26

Every film but Tri-X 400 has a new recipe. Five experts worked the films out from the makers' data sheets, set them against the few measurements of real film that can be found, and checked each other. [Matching](https://github.com/au12/Filmback/blob/main/docs/matching.md) says for each film what it rests on and how sure that is.

**What you will notice:** the films are calmer. The old ones followed tables that were about a fifth too colorful. Adam's Tri-X 400 is as it was.

### Added
- **`LAYERS`, a new word for recipes:** how much red, green and blue light each layer of a film sees, before the light becomes a print. The eight color negatives and CineStill 800T use it. A camera has to know the word: Filmback after 0.5.0 on the EOS 5D and after 0.1.0 on the EOS R.

### Changed
- **Color negatives look like a neutral lab scan of the film.** Portra 400 came a good third closer to a color chart that a lab has scanned. Yellows have lost their green tint, and leaves are a little more olive.
- **Slides are as colorful as Fujifilm measured them.** Provia 100F is four times closer to Fujifilm's own numbers, Velvia 50 three times. Kodachrome 64 and Ektachrome E100 follow the same way; for those two nobody has published a measurement.
- **Vision3 500T is now the print that a cinema shows,** with deep blacks and rich color. It was a flat scan.
- **CineStill 800T has neutral shadows.** The data shows no teal in them.
- **Black and white films differ as their makers' developments do.** Acros 100 has lost its dark skies: it sees more blue than the old recipe had it.
- **Grain** follows the makers' figures, through the same test as in their data sheets.

## v0.1.1 — 2026-12-26

The colors for *Plain* were measured anew. The first ones held a fault that the 192 colors brought to light in the engines of both cameras: where a photo is completely black, *Plain* printed white squares. No recipe changes.

## v0.1.0 — 2026-12-26

The 21 films in one place for all cameras, exactly as they are in Filmback for the EOS 5D 0.5.0 and the EOS R 0.1.0. No print changes.
