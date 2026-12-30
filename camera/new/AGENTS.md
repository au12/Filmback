# Working on Filmback for the @CAMERA@

Read `docs/development.md` first: what is where, how to build, how to test. How every Filmback looks, feels and works is in [the standard](https://github.com/au12/Filmback/blob/main/docs/standard.md); what is here wins for this camera.

**The goal:** the @CAMERA@ as a film camera. Shoot raw at full speed, develop whole rolls in the camera, at full size. Speed and dependability come before everything else. It has to be simple to use without a manual.

## Never

- **Never write to the camera:** no flash, no stored settings, no change of a property that isn't in `tests/proven.txt`. The risk of bricking has to stay essentially zero; that comes before any feature.
- **Never write to a raw,** and never replace or delete a file that Filmback didn't make.
- **Never call a function of Canon's that hasn't been called on a real @CAMERA@ before,** unless it is behind a setting that is off, and says so. Add it to `tests/proven.txt` with who called it. The same goes for how it is called.
- **Never commit Canon's code:** no ROM dump, no part of one, no firmware file. They can hold the owner's name and serial number too. The same goes for raws.
- **Never commit people's photos** unless they are free to use and a README beside them says why.

## How it should stay

- Nothing runs while photos are taken. The shutter always wins.
- Assembly has a C version beside it that gives the same bits. Prints from the camera, from `fbdev` and from the Film Lab are the same, dot for dot.
- **The films come from [au12/Filmback](https://github.com/au12/Filmback)** and are changed there, for all cameras at once. If a film looks wrong on this camera only, this camera is what gets fixed.
- `engine/` knows nothing about the @CAMERA@'s insides.
- A setting takes its byte from `spare`, so that old state files still fit.
- (... what was decided for this camera, with the reason)

## Before a push

`make test`. CI doesn't run on a push. After a change to a screen or a film, `make screens`, and look at the pictures.

When a real @CAMERA@ does something that the virtual one doesn't, teach the virtual one first, then fix Filmback. Write it down in `docs/@PAGE@`, with who saw it.

## Releases

A push to `main` where `VERSION` has its section in `CHANGELOG.md` with a date, `## vX.Y.Z — YYYY-MM-DD`. CI tests, builds the zip, and makes the tag and the release. **The first one waits for Adam's word,** after it has run in a real @CAMERA@. Every release is a full release, 0.x as well, never a prerelease.

In the changelog, keep each paragraph and each bullet on one line.

## Adam's to decide

- When the first release goes out.
