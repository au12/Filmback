# Film Lab

A web page for a computer or a phone, one for all cameras that have a Filmback. It runs the cameras' own engines in your browser. Nothing is uploaded: your photos never leave your device.

**[au12.github.io/Filmback](https://au12.github.io/Filmback/)**

To have it on your own computer, with the cameras' repositories beside this one:

```sh
make -C ../filmback-5dc lab
make -C ../filmback-eosr lab
make site && python3 -m http.server -d build/site
```

and open `http://localhost:8000`.

## Develop photos

![A roll in the Film Lab](screenshots/lab-desktop.jpg)

1. **Film.** Choose one from the shelf. The photo and all the small ones change with it.
2. **Photos.** *Add photos*, *Add a folder*, or drop them on the page. The whole card is fine, and so are photos from two cameras at once. It takes the raws, leaves out JPEGs that have a raw beside them, and leaves out prints that a camera has made.
3. **Prints.** One photo: *Save this print*. More than one: *Develop 36 photos* gives a zip with all of them, or *Into a folder* writes them where you say, in Chrome and Edge. Their names have the film in them, such as `IMG_0042 Gold 200.JPG`.

**What works**

| | |
|---|---|
| Raws from the first EOS 5D | the very print that this camera would make, dot for dot, with its grain for each photo |
| Raws from the EOS R, RAW and C-RAW | the same, as the EOS R makes it |
| JPEGs and other finished pictures, from anything | the film on top of what they are |
| Raws of other cameras | not at all. A JPEG beside such a raw takes its place, and the page says so |

Under the photo it says which Filmback makes this print: the one that you can have on your camera today, or the next one.

**Print like.** A finished picture has no camera of its own in here, so you say whose prints it should be like. The colors are the same from both. The size isn't, and neither is the grain: the EOS R's prints are larger and their grain is finer. A raw has no such choice. It holds what one sensor saw, and only the engine that was made for that sensor can read it.

**For one photo**

| | |
|---|---|
| Click a small one, or the arrow keys | look at it |
| Hold the photo | the loupe: one dot of the print, one dot of your screen |
| Drag *Plain* | compare with a print without a film |
| *Brightness*, or `+` and `-` | lighter or darker, in thirds of a stop |
| *Leave it out*, a double click, or `X` | no print of this one |

**For all of them** there are the cameras' own settings: white balance, evening out, grain, glow, the date in the corner, and for the EOS R the size.

**What a print says about itself.** The date, the camera, the lens, the exposure and the place stay in the prints of finished pictures. The owner's name and the serial numbers don't.

## Make a film

![Making a film](screenshots/lab-make.jpg)

*Make a film*, or *Change this film* under the cartridge, opens the knobs: curves, colors, grain, glow, the name and the cartridge. Below the photo is a camera with your film on its shelf. Choose which one.

*Save film* gives you a file for `FILMBACK/FILMS` on the card. The same file works in every camera. If a camera needs a newer Filmback for something in it, the page tells you. *Share* copies a link that holds the whole film. *Open* takes films from Filmback and from Soup Engine. [What the lines in the file mean.](recipes.md)

## Try the EOS R

![An EOS R on the page](screenshots/lab-camera.jpg)

This is Filmback, not a film of it: the same program that the camera runs, with a memory card in your browser's memory. Load a film, close Filmback, press the shutter a few times, open it again and develop. *Save the prints on its card* gives you what it has made.

| | |
|---|---|
| **Trash**, or Backspace | opens and closes Filmback |
| The dial, or `,` and `.` | the next film, the next frame |
| Arrows, SET, MENU, INFO, PLAY | arrow keys, Enter, Esc, `i`, `p` |
| The shutter, or the space bar | takes the photo that you see |
| The display | takes a finger or the mouse |

It develops much quicker than a camera would. The 5D's Filmback can't be tried this way: what it does lives in Canon's menu.

## How it is made

`lab/page` is the page. The films come from `films/`. **Everything that happens to a picture happens in the cameras' own code,** built for the browser in their repositories, by `make lab`. No engine code is in here.

| In a camera's `build/lab` | |
|---|---|
| `engine.wasm` | its engine, answering in the words below |
| `camera.json` | its name, the models whose raws it reads, the sizes of its prints in the order of the engine's numbers, how long each takes, and which words of a recipe need which version |
| `screen.js`, `screen.css` | its screen and its buttons for the page. What such a screen has to do is at the top of the EOS R's |

**Which version goes online** is in `lab/cameras.json`: one commit of each camera, the checksum of its engine, and the release that makes the same prints, if there is one. `lab/cameras.py take` writes it down, but only from a clean commit that is on the camera's `main`. `lab/cameras.py fetch` builds exactly that, and `make site PINNED=1` stops if the engine isn't the one that was tried, byte for byte.

**What every engine answers.** Numbers go in and out, pictures lie in its memory, red, green, blue and one empty byte.

| | |
|---|---|
| `lab_api()` | 1. Counts up when one of these functions changes what it means |
| `lab_wide(size)` | how wide its prints are, size 0 first. 0: there is no such size |
| `lab_print_room(size)` | the memory that the largest print needs |
| `lab_room(bytes)`, `lab_keep()`, `lab_clear()` | memory; keep what is there now; give back the rest |
| `lab_film(text, length)` | reads a recipe. Gives the line with a mistake, or 0 |
| `lab_opts(ev, wb, even, no grain, no glow, stamp, size)` | the settings, brightness in 1/100 stop |
| `lab_develop(raw, length, out, room, quality, seed)` | a raw to a finished JPEG. Gives its length, or a mistake below 0 |
| `lab_look(raw, length, out, side)` | the same, small and at once, turned as the camera was held; then `lab_looked_w()`, `lab_looked_h()`, `lab_turned()`, `lab_date()` |
| `lab_error(n)` | a mistake in words |
| `lab_seed(folder, number, adobe)` | the grain that this camera gives a photo |
| `lab_label(out, w, h)` | the cartridge's label, rolled out flat |
| `lab_colors`, `lab_lighter`, `lab_meter`, `lab_light`, `lab_glow`, `lab_stamp`, `lab_grain` | a finished picture, or a part of one: its colors, its brightness, the glow, the date, the grain |

**The tests.** `make test-lab` makes prints with the page's engines and with each camera's `build/fbdev`, and compares them dot for dot. Then it uses the page in a browser like a person does, on a desk and on a phone. `make screens` takes the pictures for this page.

**A camera that comes later** brings the same things along. Its line in `lab/cameras.json` puts it on the page.
