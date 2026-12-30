<p align="center"><img src="icon.png" width="132" alt=""></p>

<h1 align="center">Filmback for the @CAMERA@</h1>

<p align="center">
Turns the Canon @CAMERA@ into a film camera.<br>
Load a film, shoot raw at full speed, develop the whole roll in the camera.<br>
Every print is a full-size JPEG, (... W x H), made from the raw.
</p>

<p align="center">
<img src="docs/screenshots/home.png" width="49%" alt="(... what is on the first screen)">
<img src="docs/screenshots/darkroom.png" width="49%" alt="The darkroom: a print coming up under the red light">
</p>

**Being built.** It has never run in a real @CAMERA@. There is nothing to install yet.

## What it does

- **Rolls.** 12, 24, 36 or 72 frames, or no end. When one is full, the next begins by itself.
- **Nothing runs while you shoot.** Filmback works out afterwards which photo is on which roll.
- (... more, each with a bold beginning)

[How to use it](docs/using.md) · [The films](docs/films.md)

## Film Lab

A web page for a computer or a phone, one for all cameras that have a Filmback. Drop your raws on it and take the prints, the camera's own, dot for dot. Your photos stay on your computer.

**[au12.github.io/Filmback](https://au12.github.io/Filmback/)**

## Safe by design

- **Canon's firmware is never written to,** and neither are the camera's settings. Filmback lives on the card.
- **Take the card out and it is a plain @CAMERA@.**
- Everything Filmback asks of the camera has been asked of a real one by other programs before. [The list](tests/proven.txt) says by whom.

[What can go wrong, and what then](docs/safety.md)

## Install

You need (... the camera, the firmware).

1. (... at most four steps)

[Each step in detail](docs/install.md) · [Getting rid of it](docs/install.md#getting-rid-of-it)

## Speed

(... one print, a roll of 36. Measured on a real camera, or counted in the virtual one?)

## Limits

- Only the @CAMERA@, only firmware (... which).
- It develops raws. With JPEG only there is nothing to develop.
- Formatting a card in the camera removes Filmback from it.
- The films are as close as tables and scans can bring them. Nobody has compared them with a real roll of the same scene.

## The screens

| | |
|---|---|
| ![The film shelf](docs/screenshots/shelf.png) | ![The film shelf, in black and white](docs/screenshots/shelf-bw.png) |
| ![The roll is full](docs/screenshots/full.png) | ![A roll is done](docs/screenshots/developed.png) |
| ![The rolls](docs/screenshots/prints.png) | ![A roll of prints](docs/screenshots/roll.png) |
| ![The settings](docs/screenshots/settings.png) | ![Help](docs/screenshots/help.png) |

## More

| | |
|---|---|
| [Installing](docs/install.md) | the firmware, the switch, the card, updating, getting rid of it |
| [Using it](docs/using.md) | buttons, rolls, developing, settings |
| [Films](docs/films.md) | all of them, how they were matched, and how to make your own |
| [Film Lab](docs/film-lab.md) | photos, whole rolls and films of your own, on a web page |
| [Safety](docs/safety.md) | what it does to the camera, and what happens if |
| [The first-run list](docs/first-run.md) | everything once, from harmless to risky |
| [Troubleshooting](docs/troubleshooting.md) | and reporting a fault |
| [How it works](docs/how-it-works.md) | rolls, the engine, speed |
| [The camera](docs/@PAGE@) | what is known about Canon's side |
| [Development](docs/development.md) | building, tests, the virtual @CAMERA@ |
| [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) | |

Filmback is there for [other cameras](https://github.com/au12/Filmback#readme) too, with the same films and the same idea of a roll.

## Thanks

- [Magic Lantern](https://www.magiclantern.fm): (... what was learned from it)
- [M-Film](https://github.com/HNGSeries/mfilm-canon-film-simulation): shoot first, develop the roll later, and cartridges that look like the real ones.
- [Soup Engine](https://github.com/jiijii0/soup-engine): the recipe format is its own.
- The [RawTherapee Film Simulation Collection](https://rawpedia.rawtherapee.com/Film_Simulation) by Pat David, Pavlov Dmitry and Michael Ezra: how each film turns its colors.
- [spektrafilm](https://github.com/andreavolpato/spektrafilm) by Andrea Volpato and [Film Lab](https://github.com/risan/filmlab) by risan, for reading the makers' data sheets: what each layer of a film sees.
- [Barlow](https://github.com/jpt/barlow), the letters, by Jeremy Tribby, under the SIL Open Font License.

## License

[GPL-2.0-or-later](LICENSE), like the projects it builds on. The letters are made from Barlow and stay under the [SIL Open Font License](docs/OFL.txt). The film recipes in `films/` are under [CC BY-SA 4.0](films/LICENSE.md).

Canon and EOS are trademarks of Canon Inc. The names of the films and their makers belong to their owners, and so does the look of the real cartridges, which the ones here are a bow to. None of them has anything to do with this or supports it. You use it at your own risk.
