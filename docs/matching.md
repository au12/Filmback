# Matching

What each film was matched to, and how sure we are.

- **measured:** compared with real film, in numbers, and it says which.
- **tables:** fitted to tables that others made from real film.
- **by hand:** from its closest relative, by eye and by description.

A roll of film looks different from every scanner and every lab, so there is no single right answer. What we mean by a negative film's look is a neutral scan of it.

**Every color film is made in two steps** since v0.3.0: the look it had before, and on top of it the chemistry of the real film, as [A new film](new-film.md) describes. The first three columns are about the look.

| Film | Tones | Colors | Grain and glow | Chemistry from |
|---|---|---|---|---|
| **Portra 400** | measured in people's scans | tables | from the 800T, by the maker's figures | its data sheet |
| **Gold 200** | measured in people's scans | by hand | the same | its data sheet, twice as strong |
| **Portra 160** | what is known of the film | tables | the same | its data sheet |
| **Portra 800** | what is known of the film | tables | the same | its data sheet, twice as strong |
| **UltraMax 400** | what is known of the film | by hand | the same | its data sheet |
| **Ektar 100** | what is known of the film | tables | the same | its data sheet |
| **Pro 400H** | what is known of the film | by hand | the same | its data sheet |
| **Superia 400** | what is known of the film | tables | the same | its data sheet; it keeps its color where the data takes some away |
| **CineStill 800T** | what is known of the film | by hand | measured in one lab scan | the data sheet of Vision3 500T, the film it is made from |
| **Vision3 500T** | what is known of the film | by hand | from the 800T | its data sheet |
| **Kodachrome 64** | what is known of the film | tables | from the 800T, by the maker's figures | its data sheet |
| **Ektachrome E100** | what is known of the film | tables | the same | its data sheet |
| **Provia 100F** | what is known of the film | tables | the same | its data sheet; it keeps half of the color that the data takes away |
| **Velvia 50** | what is known of the film | tables | the same | its data sheet, with the dyes of Velvia 100 |
| **Tri-X 400** | Adam's own, by eye | Adam's own | Adam's own | none |
| **HP5 Plus 400** | what is known of the film | tables | from the 800T, by the maker's figures | none |
| **FP4 Plus 125** | what is known of the film | tables | the same | none |
| **T-Max 100** | what is known of the film | tables | the same | none |
| **Acros 100** | what is known of the film | tables | the same | none |
| **Delta 3200** | what is known of the film | tables | the same | none |
| **Plain** | no film | no film | none | none |

## The 14 films of v0.4.0

Adam picked them on 2026-12-27 from pictures of 21.

**Three are made by the rules,** with a card in [`match/films.json`](../match/films.json):

| Film | Tones and amount of color | Chemistry from |
|---|---|---|
| **Verita 200D** | between UltraMax 400 and Kodachrome 64 | Kodak's data sheet, as spektrafilm has it |
| **Ultra 50** | by hand, `match/look/ULTRA50.FLM` | read off [Agfa's data sheet of 1998](https://tables.pirate-photo.fr/documents/agfafilms-1998.pdf), page 8, with the dyes of Gold 200. How strongly its layers hold each other back is a guess between Ektar 100 and Portra 160 |
| **Phoenix 200** | by hand, `match/look/PHOENIX.FLM` | read off [Harman's data sheet of 2024](https://www.macodirect.de/media/pdf/ba/db/a1/HP2001_Datenblatt_d.pdf), with the dyes of Gold 200. It keeps half of the color that the data takes away |

**Eleven are by hand:** from the closest relative, and from what makers and photographers say about the film. No chemistry is promised for them.

| Film | Made | From | What sets it apart |
|---|---|---|---|
| **ColorPlus 200** | by hand | Gold 200 | an older, plainer emulsion: faded shadows, quieter greens, warm |
| **Superia 1600** | by hand | Superia 400 | open, green shadows, less color, a lot of grain |
| **Vista 200** | by hand | UltraMax 400 | reds and oranges first |
| **Lomography 800** | by hand | Portra 800 | warmer, more color, reds toward pink |
| **CineStill 400D** | by hand | CineStill 800T | daylight, soft tones, the glow in a warm orange |
| **Kodachrome 200** | by hand | Kodachrome 64 | less contrast and color, warmer, coarse grain |
| **Aerochrome** | by hand | a slide film's tones | see below |
| **HIE Infrared** | by hand | Tri-X's grain, coarser | see below |
| **Pan F Plus 50** | by hand | FP4 Plus 125 | more contrast, hardly any grain |
| **Ortho Plus 80** | by hand | FP4 Plus 125 | sees no red: `BW` without a share of it |
| **Neopan 1600** | by hand | HP5 Plus 400, pushed | hard and deep, less grain than Delta 3200 |

**The infrared films can't see infrared here.** The camera keeps nearly all of it out, so a leaf's glow is a guess from its green. `BW` and `LAYERS` with numbers below 0 do that: what is green and not blue counts as infrared. A green shirt glows as well, which it wouldn't on the real film, and a distant view doesn't lose its haze. Deep reds can differ from one camera to the next more than on other films.

## How sure the chemistry is

- **What each layer sees** is the maker's own, from the data sheet.
- **How strongly the layers hold each other back** is in no data sheet. One number a film in [`match/films.json`](../match/films.json), an estimate.
- **One and a half times as strong** is taste. Adam chose it on 2026-12-27, between the calculated strength and twice that, with six photos of every film in front of him. For Gold 200 and Portra 800 he chose twice.
- **For Superia 400 and Provia 100F memory won.** The data made both duller than people know them.
- It moves each of the first 14 films by 1.9 to 3.1 on average (CIEDE2000). The films are 6.7 apart now, 5.6 before.

*Tables* are the [RawTherapee Film Simulation Collection](https://rawpedia.rawtherapee.com/Film_Simulation), version 2015-09-20, by Pat David, Pavlov Dmitry and Michael Ezra, CC BY-SA 4.0. Blues follow them only part of the way, because several of the tables turn skies in a way that scans don't.

Nobody has held a print next to a frame of real film of the same scene yet.
