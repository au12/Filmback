# Decisions

What holds for every Filmback. Each camera's own `AGENTS.md` repeats what it needs of this, in its own words, and adds what holds for that camera only. Nothing copies this page: safety must not depend on another repository.

## The camera is safe

- Filmback never writes to a camera: no flash, no stored settings.
- It never writes to a raw, and never replaces or deletes a file it didn't make.
- It calls only what somebody has called on that camera before.
- No code of Canon's in any repository, no ROM, no firmware, nobody's raws. Photos only if they are free to use, with the reason beside them.
- Nothing runs while photos are taken. The shutter always wins.

## The films

- **As close to the real film as we can get, and the same on every camera.** Adam's aim, 2026-12-26: the looks similar enough to each other, and each as accurate as possible to the original film's chemistry.
- One recipe for all cameras. If a film looks wrong on one camera, that camera's colors, brightness or noise is what gets fixed.
- Every change has a reason that somebody can check. It is written down in [Matching](matching.md), with how sure we are.
- Films have their real names. The names belong to their owners, and every page says so.
- Cartridges are honest replicas of the real ones, a bow to them. The letters are our own (Barlow), never a copy of a logo or a scan of a label.
- Tri-X 400 is Adam's own recipe, by eye. It isn't matched anew without asking him. On 2026-12-26 he saw it beside one made from Kodak's data, and kept his.
- **What a film's look is:** a color negative is a neutral lab scan with a little of a paper print in it, a slide is seen on a light table, Vision3 500T is its cinema print, black and white is developed as the maker says. Decided by the five experts of v0.2.0, by vote.
- Films may be alike if the real ones are. Nothing is made up to tell them apart.
- Halation is light, added before the film. Grain is random, comes last, and every photo has its own.
- A film's file name has eight letters at most before the dot.

## The same everywhere

- *On film it waits. With a white paper border it is printed.*
- One accent color, the film's.
- Prints from the camera, from the computer and from the Film Lab are the same, dot for dot.
- Text is short and plain, and says what it means for the person holding the camera.

## Different on purpose

- **A new film in the middle of a roll:** on the 5D it changes the whole roll, on the R it begins a new one.
- **The engines.** They differ in how a raw is read and in what each processor does well. What they have to share is what comes out, and `films/look` says what that is.

## How alike is alike enough

Distances are CIEDE2000. Portra 160 and Portra 400, two films that people do tell apart, are 1.7 apart on average. A camera may be off from the middle of all cameras by

| | |
|---|---|
| on average | 0.5 |
| in 95 of 100 colors | 1.5 |
| in any gray, skin, sky or leaf | 2.0 |

So two cameras are at most twice that from each other. This compares colors at the same brightness. It can't see how bright a camera makes a photo, nor grain or glow: those need the same scene shot with both.
