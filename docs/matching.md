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

## How sure the chemistry is

- **What each layer sees** is the maker's own, from the data sheet.
- **How strongly the layers hold each other back** is in no data sheet. One number a film in [`match/films.json`](../match/films.json), an estimate.
- **One and a half times as strong** is taste. Adam chose it on 2026-12-27, between the calculated strength and twice that, with six photos of every film in front of him. For Gold 200 and Portra 800 he chose twice.
- **For Superia 400 and Provia 100F memory won.** The data made both duller than people know them.
- It moves each film by 1.9 to 3.1 on average (CIEDE2000). The films are 6.7 apart now, 5.6 before.

*Tables* are the [RawTherapee Film Simulation Collection](https://rawpedia.rawtherapee.com/Film_Simulation), version 2015-09-20, by Pat David, Pavlov Dmitry and Michael Ezra, CC BY-SA 4.0. Blues follow them only part of the way, because several of the tables turn skies in a way that scans don't.

Nobody has held a print next to a frame of real film of the same scene yet.
