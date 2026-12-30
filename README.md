# Filmback

The films, and the rules, that every Filmback camera shares.

Filmback turns a Canon camera into a film camera: load a film, shoot raw at full speed, develop the roll in the camera. Each camera has a repository of its own, because each needs its own program:

| Camera | | |
|---|---|---|
| EOS 5D, the first one | [Filmback-5DC](https://github.com/au12/Filmback-5DC) | in use |
| EOS R | [Filmback-EOSR](https://github.com/au12/Filmback-EOSR) | in use |

**To put Filmback on your camera, go there.** This repository is where a film is made or changed, once, for all of them.

## What is here

| | |
|---|---|
| [`films/`](films) | The 35 recipes, small text files |
| [`films/look/`](films/look) | What each film makes of 192 colors, measured on all cameras |
| [Recipes](docs/recipes.md) | What can be in a recipe |
| [A new film](docs/new-film.md) | How a film gets its recipe, step by step, and who decides what |
| [`match/`](match) | The program and the film data that do it |
| [Matching](docs/matching.md) | What each film was matched to, and how sure we are |
| [Decisions](docs/decisions.md) | What holds for every Filmback |
| [The standard](docs/standard.md) | How every camera's repository looks, feels and works, and how a new one begins |
| [Film Lab](docs/film-lab.md) | The web page for all cameras, and [`lab/`](lab), where it is made |
| [A new camera](docs/new-camera.md) | How a camera takes part |

What isn't here: the engines that develop. Each camera's is made for its sensor and its processor, and has been tried with it.

## The films by themselves

Filmback for each camera comes with all of them. For a card that has it already, every [release](https://github.com/au12/Filmback/releases) here has a small zip with only the films.

## How a film changes

1. Make it by the rules in [A new film](docs/new-film.md), with a line in [Matching](docs/matching.md). Adam sees the same photos before and after, and nothing goes out until he has said yes.
2. `make look` develops the 192 colors with the engines of all cameras and writes down what comes out. `make test` checks everything.
3. A new `VERSION` and a line in the changelog.
4. Every camera looks for a new version once a week, and whenever asked. It tests the films with its own engine, takes new pictures, and opens a pull request with before and after. Nothing is merged or released by itself.

A camera takes a film as it is. If one looks wrong on only one camera, that camera is what gets fixed.

## Film Lab

<img src="docs/screenshots/lab-desktop.jpg" width="76%" alt="The Film Lab: a shelf of cartridges, a photo on film, the contact sheet of the roll below, and what the prints should be like"> <img src="docs/screenshots/lab-phone.jpg" width="21.5%" alt="An EOS R with Filmback, on a phone">

One web page for all cameras. Drop raws from the 5D and the EOS R on it, or JPEGs from anything, and take the prints: a raw gets the print that its own camera would make, dot for dot. Make a film of your own and see it on your camera's screen. Try the EOS R's Filmback. Your photos stay on your device.

**[au12.github.io/Filmback](https://au12.github.io/Filmback/)**, and [what it does](docs/film-lab.md).

## License

The recipes are under [CC BY-SA 4.0](films/LICENSE.md), the programs under GPL-2.0-or-later. The names of films and their makers belong to their owners, who have nothing to do with Filmback.
