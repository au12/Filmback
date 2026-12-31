# The standard

How every Filmback repository looks, feels and works, so that somebody who knows one camera's Filmback knows them all, and a new camera begins where the others are.

**What holds where.** Safety and the films are in [Decisions](decisions.md), and nothing here goes over it. A camera's own `AGENTS.md` wins for that camera, if it gives the reason. What Adam says wins over all of it; then fix the page that was wrong.

**Checked by a program.** `make standard` compares the cameras' repositories, beside this one, with this page. What a program can't see, such as whether a text is plain, is up to whoever changes it.

## 1. Names

| | |
|---|---|
| The product | **Filmback**, on every camera. Never *Filmback 5D* or *Filmback R* |
| A camera's repository | `au12/Filmback-` and the camera's short name in capitals, without EOS where it is clear without: `Filmback-5DC`, `Filmback-EOSR` |
| Its page | *Filmback for the EOS R*. Canon's name for the camera, without the word Canon |
| Its id in programs | small letters: `5dc`, `eosr`. In `web/camera.json` and `lab/cameras.json` |
| A version | `0.6.0` in `VERSION`, `v0.6.0` for the tag and in the changelog. Each repository counts its own |
| What gets published | `Filmback-5DC-0.6.0.zip` |

One repository for each model of camera. What all of them share is in this one: films, matching, the Film Lab, this standard.

## 2. What is in a repository

| | |
|---|---|
| `README.md` | the shop window, [see below](#3-the-readme) |
| `AGENTS.md`, `CLAUDE.md` | the camera's own rules. `CLAUDE.md` is the one line `@AGENTS.md` |
| `CHANGELOG.md`, `VERSION`, `ROADMAP.md` | the roadmap has *Next*, *Ideas*, *Deferred* with the reasons, *Shipped* |
| `LICENSE` | GPL-2.0-or-later. Recipes: CC BY-SA 4.0. Letters: OFL |
| `icon.svg`, `icon.png` | the PNG is 512 x 512 and made from the SVG |
| `engine/` | raw in, print out. Nothing about the camera's insides |
| `app/` | Filmback itself: rolls, darkroom, card, screens |
| `films/` | a copy of the films here. Never changed there |
| `web/` | what the camera brings to the Film Lab |
| `install/` | `prepare-card.sh` and `READ-ME-FIRST.txt` |
| `tools/`, `tests/` | `tools/films.py` and `tools/release.py` are copies of the masters here, in `camera/`. `tests/proven.txt` is what may be called |
| `docs/` | [the pages](#4-the-pages-in-docs), `docs/screenshots/`, `docs/films/` |
| `.github/` | the workflows, and `ISSUE_TEMPLATE/fault.yml` |

The side that touches Canon has a folder of its own, named for what it is: `boot/` on the 5D, `ml/` on the R. So has the virtual camera: `vcam/`, `vr/`.

`make` knows the same words everywhere: `host`, `card`, `zip`, `lab`, `screens`, `test`, `clean`. A camera may have more.

**Copied, not linked.** A camera's repository builds, tests and explains itself without this one. Safety must not depend on another repository.

**On GitHub** each has a description in one sentence (*Turns the Canon EOS R into a film camera: ...*), the Film Lab as its website, and the topics `filmback`, `canon`, `film-simulation`, `camera-firmware` and one for the camera.

## 3. The README

A front page, not the manual: under 250 lines. In this order, with these headings:

1. **The top,** centered: the icon at 132, the name, three lines (*Turns ... into a film camera. / Load a film, shoot raw at full speed, develop the whole roll in the camera. / Every print is a full-size JPEG, W x H, made from the raw.*), then two pictures side by side: the first screen and the darkroom.
2. **Where it stands,** one short paragraph: what has run on a real camera and what hasn't, that the card out means a plain camera, and a link to Install.
3. **What it does:** bullets with a bold beginning, one or two lines each, a link where there is more.
4. **Film Lab:** a short paragraph and the one address, [au12.github.io/Filmback](https://au12.github.io/Filmback/).
5. **Safe by design**
6. **Install:** which camera, which firmware, then at most four steps.
7. **Speed:** for one print and for a roll of 36, and whether it was measured on a real camera or counted in the virtual one.
8. **Limits:** honest ones.
9. **The screens:** pictures in two columns, taken in the virtual camera.
10. **More:** one line for each page in `docs/`, then the line about [the other cameras](../README.md).
11. **Thanks** and **License,** with the sentence about Canon and the films' makers.

It welcomes people. It says once what isn't proven, and leaves the rest to the safety page.

## 4. The pages in docs

The same names everywhere, so that a link can be guessed. Each has at least these parts:

| Page | Its parts |
|---|---|
| `install.md` | What you need, the steps by number, Updating, More cards, Formatting, Getting rid of it |
| `using.md` | Buttons, Load a film, Shoot, Develop, Settings, Leaving Filmback out |
| `films.md` | all films by kind, How close are they?, The cartridges, Your own |
| `film-lab.md` | a pointer to the page here, and what this camera brings to it |
| `safety.md` | What it does to the camera, What happens if ..., What the tests look at |
| `first-run.md` | a list to tick off, from harmless to risky. It ends with the report |
| `troubleshooting.md` | Starting, Shooting, Developing, Reporting a fault |
| `how-it-works.md` | Rolls, Developing a frame, Cleaning up, Speed, On the camera's side |
| `development.md` | Building, What is where, Adding things, Three rules, the virtual camera, The tests, Releases |
| the camera's name, such as `eos-r.md` | what is known about Canon's side, and who saw it |

A camera whose screens are more than another's with new pictures also has `design.md`: what was decided, and why.

`docs/screenshots/` has at least `start`, `home`, `shelf`, `shelf-bw`, `darkroom`, `developed`, `full`, `prints`, `roll`, `settings` and `help`. `make screens` takes all of them.

## 5. The voice

- Short and plain. It says what something means for the person holding the camera.
- US English: color, gray, center.
- *Filmback* does things, *you* do things. No *we*, except for how sure we are of a film.
- What has never run on a real camera is called that. *Counted* is not *measured*.
- A setting, a button or a line on the screen is in italics, *Develop it*. Canon's words are spelled as in Canon's menu.
- No exclamation marks, no praise, no talk about how clever it is inside.
- In a changelog, each paragraph and each bullet is one line. What changes for people comes first, and whether they have to do something before they update.

## 6. The look

**The icon** is the back of the camera in front of the evening on its screen: the frame of film, half raw squares, half mountains. The same sky, mountains and colors for all; only the camera is another one. No name and no logo of Canon's.

**The start picture** is what the camera in the icon has on its screen.

**The screens** are black, and one color is the film's.

| | | |
|---|---|---|
| Ground | `#000000` | also between photos |
| Letters | `#F7F4EE` | warm white |
| Letters that say less | `#C4BFB6` | |
| Lines, round buttons | `#8A857D` | |
| Boxes | `#242220` | |
| Paper | `#F4F0E8` | the edge of a print |
| Dark letters on the film's color | `#0B0A09` | |
| Before there is a film | `#FABA1A` | |

A screen with fewer colors takes its nearest ones. Red is for the darkroom's light and for what can't be undone.

- **Letters are Barlow,** Semi Condensed, in at most five sizes. The smallest can be read at arm's length and in the sun: about 1/20 of the screen's height.
- **One filled button on a screen,** in the film's color. It is what SET does.
- ***On film it waits. With a white paper border it is printed.*** On every screen that has the room for it.
- **The cartridge** stands at the left of the first screen, with the film coming out of it. It is drawn by the program after the real one, never a scan or a logo.
- **The frame counter** is large, the length small behind it: **14**/36.
- **The darkroom** is under red light, and the print comes up as it is made.
- Large and few things on a screen. What fits on the first one doesn't scroll.
- No sound, no fades, nothing that takes time. A picture that isn't ready yet comes later, soft first.

More pixels are used for sharper letters and real photos, not for more things.

## 7. The hands

| | |
|---|---|
| **Trash** | opens Filmback, and closes it from anywhere |
| **SET** | does what the filled button says |
| **Dials, joystick, arrows** | choose |
| **MENU** | one step back |
| **PLAY** | the photo |
| **INFO** | more about what is on the screen, or help |
| **Shutter, half pressed** | closes Filmback at once. It always wins |

Everything works without touch. If the camera has it, everything works with it too.

The first screen has five things, in this order: **Develop, Film, Prints, Settings, Camera.**

**The same words** for the same things: *roll*, *frame*, *load*, *develop*, *print*, *shelf*, *contact sheet*, *darkroom*. Not *canister*, *filter*, *preset*, *export*, *render*.

**The same settings,** by the same names, where a camera has them:

| Setting | Values, the first is how it comes |
|---|---|
| White balance | The camera's, The film's |
| Even out brightness | Off, On |
| Date on the print | Off, Orange, Amber, Red dots |
| Prints go | In a folder for each roll, Beside the raws |
| When a roll is full | Develop it, then what this camera can do instead, Nothing |
| Start picture | on at the first opening after switching on |
| Detailed log | Off, On |
| Help and report | *Write a report* |

A setting counts at once; there is no Save. One that asks something of the camera that nobody has tried is off, and says so.

## 8. How it behaves

- Rolls of 12, 24, 36, 72 frames, or no end. Which photo is on which roll is worked out afterwards, from the card.
- Nothing runs while photos are taken.
- A full roll develops by itself once the camera is left alone, after a countdown of 20 seconds. Any button stops it.
- Developing stops for a photo, and goes on where it was. If the battery runs out, one frame is lost at most.
- Prints are full size from the start, in `DCIM/ROLL0001` and so on, with the raw's number. A JPEG of the camera's is never replaced.
- A print in a roll's folder has a name of its own, so that all photos can go into one folder on another device: `IMG_0042` becomes `FB_0042.JPG`, on a second film `FB2_0042.JPG`, then `FB3_0042.JPG`. The number stays the raw's. Cameras take eight letters at most, so there is no room for `IMG_0042-FB`. A roll that runs on into another folder has `101F0042.JPG` for what is in there. Beside its raw a print keeps the raw's name: Canon tells by it that they belong together.
- What a camera does better than the others is welcome. What it does *differently* needs a reason, in [Decisions](decisions.md#different-on-purpose).

## 9. The card and the report

- Everything of Filmback's is in `FILMBACK/`: `FILMS/`, `VERSION.TXT`, its state, its log, `REPORT.TXT`.
- `sh prepare-card.sh /Volumes/EOS_DIGITAL` prepares and updates a card, on every camera. It touches what is Filmback's, and the card's mark. A film that somebody has changed stays.
- Old state files still work after an update: a new setting takes its byte from `spare`.
- The report is one file. It begins with what looks wrong in plain words; then come versions, times, rolls, settings, what the camera has to spare, and the log. No names, no serial number, no pictures.

## 10. Tests and releases

- `make test` runs everything that needs no camera, on a virtual one that runs the very files from the card and is **stricter than the real one.** When a real camera does something else, the virtual one learns it first, then Filmback is fixed.
- Assembly has a C version beside it that gives the same bits. Prints from the camera, from `fbdev` and from the Film Lab are the same, dot for dot.
- The same films look the same: [How alike is alike enough](decisions.md#how-alike-is-alike-enough).
- **CI runs for releases and by hand.** The one workflow with a clock is `films.yml`, once a week.
- **A release** is a push to `main` whose `VERSION` has a section with a date in `CHANGELOG.md`, and no tag yet. It gives one zip, the one that the tests ran on. What is in it, and its `VERSION.TXT`: [A release](new-camera.md#a-release). `tools/release.py` checks it.
- **Every release is a full release on GitHub,** 0.x as well, never a prerelease. Adam's word, 2026-12-30. What hasn't run on a real camera is said in the notes and the README. 1.0 is the first one that has done many rolls in real cameras.

## 11. A new camera

Each step ends with something that works, and nothing goes on a camera before its step.

1. **Is it possible?** Which firmware, who has run programs on it, how it is started, how the start is undone. If nobody has started anything on it, that comes first, and it is Adam's decision.
2. **The repository.** Adam creates `au12/Filmback-NAME`, empty. Then:

       python3 tools/standard.py new ../filmback-name "EOS 5DS R" --repo Filmback-5DSR --raw CR2

   lays out the README, `AGENTS.md`, every page with its parts, the issue form and the license. What begins with `(...` has to be filled in.
3. **The engine,** taken from the camera whose raw and processor are closest. `fbdev` develops raws on a computer before anything runs on a camera.
4. **The films:** [A new camera](new-camera.md). From here on the prints are the family's.
5. **The virtual camera** and `tests/proven.txt`, before the first line that calls Canon.
6. **The screens,** from the closest camera's `app/`, by parts 6 and 7 of this page. Adam sees pictures of them before they are built in.
7. **The Film Lab** gets the engine: `make lab`, and a line in `lab/cameras.json`.
8. **The first run** on a real camera, by `first-run.md`. Its report comes back, and the README says what has run.
9. **The first release,** on Adam's word. The camera gets its line in [the table here](../README.md), and `tools/standard.py` finds nothing.

## 12. Where a camera differs today

`tools/standard.py` knows those of these that it can see. It says so if there is another, and asks to have a line taken out once it is no longer true.

| | |
|---|---|
| EOS 5D | INFO is help |
| EOS 5D | Its Film Lab page describes the 5D's own old one, which is still online beside the shared one |
| EOS 5D | Has one `.fir` in its repository and its zip: Magic Lantern's installer for it, which is GPL and not Canon's. Adam's word, 2026-12-30. `release.py` knows its sum |
| EOS R | *Detailed log* is on the help screen, not among the settings |

## 13. When this page changes

A rule for one camera goes into its `AGENTS.md`. A rule for all goes here, in the same push as the reason for it, and the check with it if a program can see it. Then each camera follows with its next release, not before: nobody gets an update for the sake of a word.
