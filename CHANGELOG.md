# Changelog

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
