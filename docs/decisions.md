# Decisions

What holds for every Filmback. How they look, feel and work is in [The standard](standard.md). Each camera's own `AGENTS.md` repeats what it needs of this, in its own words, and adds what holds for that camera only. Nothing copies this page: safety must not depend on another repository.

## The camera is safe

- Filmback never writes to a camera: no flash, no stored settings.
- It never writes to a raw, and never replaces or deletes a file it didn't make.
- It calls only what somebody has called on that camera before.
- No code of Canon's in any repository, no ROM, no firmware, nobody's raws. Photos only if they are free to use, with the reason beside them.
- Nothing runs while photos are taken. The shutter always wins.

## The films

- **The film as people remember it, on its real chemistry.** Adam, 2026-12-27: less a table that is exact, more a romantic version of the film, with its real color and cross sensitivities underneath. And the same on every camera.
- **Every film has a character of its own.** v0.2.0 followed data sheets and lab scans closely, and the films became too much alike. Adam put the old ones back. Since v0.3.0 each color film has the look it had, and on top of it what sets the real film apart from its kind.
- **The strength is 1x: the chemistry as calculated, for every film, on every camera, and for every film to come.** Adam decided that on 2026-12-30. It was one and a half times before, and twice for Gold 200 and Portra 800. No film gets a strength of its own.
- **A new film follows the same rules,** so that it comes out like the others: [A new film](new-film.md). Adam asked for that on the same day.
- One recipe for all cameras. If a film looks wrong on one camera, that camera's colors, brightness or noise is what gets fixed.
- Every change has a reason that somebody can check. It is written down in [Matching](matching.md), with how sure we are.
- Films have their real names. The names belong to their owners, and every page says so.
- Cartridges are honest replicas of the real ones, a bow to them. The letters are our own (Barlow), never a copy of a logo or a scan of a label.
- Tri-X 400 is Adam's own recipe, by eye. It isn't matched anew without asking him. On 2026-12-26 he saw it beside one made from Kodak's data, and kept his.
- Halation is light, added before the film. Only the red in a light glows; white and blue lights stay clean, bright areas get nothing on top. Adam chose that on 2026-12-27 from pictures of both ("way more natural"). Every camera has it. Grain is random, comes last, and every photo has its own.
- A film's file name has eight letters at most before the dot.

## The same everywhere

- *On film it waits. With a white paper border it is printed.*
- One accent color, the film's.
- A print never has the name of the camera's own JPEG, unless it lies beside its raw. Adam asked for it on 2026-12-31: with RAW + JPEG there were two files of the same name, which gets in the way on another device.
- Prints from the camera, from the computer and from the Film Lab are the same, dot for dot.
- Text is short and plain, and says what it means for the person holding the camera.

## Different on purpose

- **A new film in the middle of a roll:** on the 5D it changes the whole roll, on the R it begins a new one.
- **The engines.** They differ in how a raw is read and in what each processor does well. What they have to share is what comes out, and `films/look` says what that is.

## How alike is alike enough

Distances are CIEDE2000. Portra 160 and Portra 400, two films that people do tell apart, are 2.9 apart on average, and about 1 is the least that one can see. A camera may be off from the middle of all cameras by

| | |
|---|---|
| on average | 0.5 |
| in 95 of 100 colors | 1.5 |
| in any gray, skin, sky or leaf | 2.0 |

So two cameras are at most twice that from each other. This compares colors at the same brightness. It can't see how bright a camera makes a photo, nor grain or glow: those need the same scene shot with both.
