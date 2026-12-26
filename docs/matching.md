# Matching

What each film was matched to, and how sure we are. The recipes are from v0.2.0, when five experts went over every film, checked each other's work and voted. Tri-X 400 is Adam's own and stayed as it was.

- **Measured:** compared with real film, in numbers. The table says which.
- **Modeled:** worked out from the maker's data sheets: which light each layer sees, its curves, its dyes, then a print, a scan or a slide on a light table.
- **Judged:** somebody had to choose, because nothing says it. The reason stands beside it.

| Film | Colors and tones | How sure |
|---|---|---|
| **Portra 400** | modeled, set on a lab scan of a color chart | measured, on one chart from one lab |
| **Portra 160** | modeled | the model passed on Portra 400 |
| **Portra 800** | modeled | the same |
| **Gold 200** | modeled. Its contrast is from people's scans, its warmth is judged | less sure |
| **UltraMax 400** | modeled, contrast judged | the same as Portra 160 |
| **Ektar 100** | modeled, contrast judged: Kodak calls it "ultra-vivid" | the same |
| **Pro 400H** | modeled, one stop over, as people shoot it | less sure |
| **Superia 400** | modeled, set on Fuji's chart of Super 400, its ancestor, on paper | measured, on a relative |
| **CineStill 800T** | modeled: Vision3 500T in C-41, a little harder. Its glow follows one lab scan | contrast judged |
| **Vision3 500T** | modeled as a print on Kodak's cinema film 2383 | half of its color shift in the shadows is judged |
| **Provia 100F** | modeled, set on Fuji's chart of Provia itself | measured, six colors |
| **Velvia 50** | modeled, set on Fuji's charts of Velvia 100 and 100F | measured, on two relatives |
| **Kodachrome 64** | halfway between the model and the old recipe, less colorful by what the old ones overdid on Provia and Velvia | judged |
| **Ektachrome E100** | the same | judged |
| **Tri-X 400** | Adam's own, by eye | his |
| **HP5 Plus 400** | modeled: Ilfotec HC, grade 2 paper | no real negative compared |
| **FP4 Plus 125** | modeled: Ilfotec HC, grade 2 paper, its last two stops judged | the same |
| **T-Max 100** | modeled: D-76, grade 2 paper | the same |
| **Acros 100** | modeled: D-76, grade 2 paper. How much red it sees is judged | the same |
| **Delta 3200** | modeled: Microphen, grade 3 paper | the same, and its grain is judged |
| **Plain** | no film | |

## What was measured on real film

Distances in a* and b*, on average. The model was set with these same charts, so they are not a blind test.

| | Before v0.2.0 | Now |
|---|---|---|
| Portra 400, ten colors, scanned on a Noritsu | 9.8 | 5.7 |
| Super 400 on paper against Superia 400, six colors | 10.8 | 8.6 |
| Provia 100F, six colors, by Fujifilm | 17.0 | 4.1 |
| Velvia 100 and 100F against Velvia 50, six colors, by Fujifilm | 19.1 | 5.4 |

The slides before v0.2.0 followed tables that turned out about a fifth too colorful.

## What "the film" is

- **A color negative** has no colors of its own until somebody prints or scans it. Ours are 80 % a neutral lab scan and 20 % a print on paper.
- **A slide** is seen on a light table, with a gray card as bright as on the other films.
- **Vision3 500T** is the print that a cinema gets.
- **Black and white** is developed as the maker says and printed on normal paper. So films differ as their makers' developments do.

Light skin is still a little more yellow on the negatives than on the lab scan, and a little paler on the slides than it should be.

## Grain, glow and sharpness

- **Grain:** the data sheets' own test, on our prints: a flat gray through a round hole of 48 thousandths of a millimeter. Slides follow the RMS number of their sheet, color negatives Kodak's Print Grain Index from Portra 400 on, black and white the RMS number through its developer and paper. Ilford publishes none: HP5 is taken as Tri-X, FP4 as 11, Delta 3200 is a judgment. Adam's Tri-X with its 53 is within the doubt of Kodak's 17.
- **Glow:** its ring follows from the base, 0.13 mm of acetate. CineStill's strength was set on one lab scan. For the other color negatives nobody has published a number, so it is small and judged. Slides, black and white and Vision3 have none: their backing swallows it, or nobody has shown any.
- **Sharpness** is the weakest part. It follows what is known of each film, not its curves.

## Where the numbers come from

- Data sheets as read by others: [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato (color films, papers, 2383), [Film Lab](https://github.com/risan/filmlab) by risan (Velvia 50, the Noritsu chart, Fuji's charts), [FLX Film Lab](https://github.com/taketime/flx-film-lab) by F. Jablonka and [Negs](https://github.com/noahhaasis/negs) (black and white), all CC BY-SA 4.0; paper from [spectral_film_lut](https://github.com/JanLohse/spectral_film_lut) (MIT). Only their data was used, none of their programs.
- Fujifilm's charts: [Research & Development 49](https://asset.fujifilm.com/www/jp/files/2019-10/d2a435c2e3c6481447ecdbc0c29d75f0/rd_report_ff_rd049_003.pdf) (2004) for the slides, 44 (1999) for Super 400.
- Kodak: [F-4016](https://125px.com/docs/unsorted/kodak/f4016.pdf), [F-4017](https://125px.com/docs/unsorted/kodak/f4017.pdf), [Ektar](https://www.kodakprofessional.com/sites/default/files/2025-07/e4046.pdf), [2383](https://www.kodak.com/content/products-brochures/Film/KODAK-VISION-Color-Print-Film-2383-3383-data-sheet.pdf). Fujifilm: [Acros](https://juneleung.github.io/filmdoc/fuji/Acros-120_AF3-083E.pdf).
- Until v0.1.1 most colors came from the [RawTherapee Film Simulation Collection](https://rawpedia.rawtherapee.com/Film_Simulation), version 2015-09-20, by Pat David, Pavlov Dmitry and Michael Ezra, CC BY-SA 4.0. Half of Kodachrome and Ektachrome still does.

Nobody compared these readings with the makers' graphs line by line.

## What would settle most of it

A roll each of Portra 400, Gold 200 and Provia, with a color chart, a gray card and a face on it, from two stops under to three over, in daylight and under lamps, beside a raw of the same scene. Then half of the frames set the recipe, and the other half say how far off it is.
