# Recipes

A film is a text file: one word and its values a line, `#` for a comment. Its name has eight capital letters or digits at most, and `.FLM`. [`films/ORDER.TXT`](../films/ORDER.TXT) says which film comes first on the shelf.

The quickest way to make one is the [Film Lab](https://au12.github.io/Filmback-5DC/).

| Key | Values | |
|---|---|---|
| `NAME` | up to 19 characters | needed; everything else can be left out |
| `DESC` | up to 55 characters | the line under the name |
| `MAKER` | up to 19 characters | who makes it |
| `ISO` | 1 to 12800 | the number on the cartridge. It changes nothing in the print |
| `KIND` | `NEGATIVE` `SLIDE` `BW` `CINE` | the word below the number |
| `ACCENT` | red green blue, 0 to 255 | the cartridge's color, and the screen's |
| `ACCENT2` `ACCENT3` | the same | the cartridge's second color, and a third that few designs use |
| `LABEL` | 0 to 25 | the cartridge's design. 0 to 7 are for films of your own, 8 to 25 belong to the films that come with Filmback |
| `WORDS` | up to 15 characters | the large words on the cartridge, if they aren't the name |
| `WB` | `AS_SHOT` `DAYLIGHT` `SHADE` `CLOUDY` `TUNGSTEN` `FLUORESCENT` `FLASH` | the light it is made for. Counts only when the setting *White balance* is *The film's* |
| `EXPOSURE` | -3 to 3 | stops lighter or darker |
| `CONTRAST` | 40 to 200 | of the base print; 100 is normal |
| `CURVE` | pairs, 0 to 255 | in, out, in, out ... up to 20 pairs. A straight line changes nothing |
| `CURVE_R` `CURVE_G` `CURVE_B` | the same | for one color, after the common curve |
| `LAYERS` | nine, in percent | how much red, green and blue light the film's red layer sees, then its green one, then its blue one. A row that adds up to more or less than 100 is brought there, so gray stays gray. Black and white has `BW` instead |
| `MIX` | nine, in percent | the same on the print, once the light has become one: how much of red, green and blue goes into red, then into green, then into blue. Each row is brought to 100 |
| `FADE` | two, -50 to 100 | how much color goes away in the deepest shadows and in the brightest light, in percent. 41 and 55 if left out |
| `SAT` | 0 to 400 | how much color, in percent |
| `HUE_SAT` | six, 0 to 400 | the same for reds, yellows, greens, cyans, blues, magentas |
| `HUE_ROT` | six, -120 to 120 | turns those hues, in degrees |
| `HUE_LUM` | six, 0 to 400 | makes them lighter or darker, in percent |
| `SPLIT_SH` | red green blue | a tint for the shadows, on the scale of 0 to 255. Small numbers do a lot |
| `SPLIT_HI` | red green blue | a tint for the highlights |
| `BW` | red green blue, in percent | black and white, with this much of each color in the gray. `BW 46 46 8` darkens skies like a yellow filter |
| `HALATION` | amount, threshold, radius | the glow around lights: how strong (0 to 400), how bright a spot must be (0 to 254), how far away its ring is (1 to 41). 26 is what 35 mm film has |
| `HAL_TINT` | red green blue, 0 to 255 | the glow's color |
| `GRAIN` | 0 to 100 | how strong |
| `GRAIN_SIZE` | 0 to 100 | how coarse |
| `SHARP` | 0 to 100 | how crisp |

The camera is kind to people's own films: it passes over words it doesn't know, and pulls numbers into their range. Films from here have to be exact, and the tests say so.

## In which order

The camera develops a photo in these steps:

1. The raw becomes light, in the same colors on every camera. Hot pixels and color noise go.
2. `HALATION` is added to the light, wherever a lamp or a window is.
3. `LAYERS`: how much of each color of that light the film's three layers see. For black and white, `BW` mixes it into one instead.
4. The light becomes a plain print, as hard or soft as `CONTRAST` says.
5. `MIX`: the same on the print. It is what the layers do to each other.
6. `EXPOSURE`, `CURVE`, then a curve for each color.
7. `HUE_SAT`, `HUE_ROT`, `HUE_LUM`: each hue for itself. Then `SAT`, the two tints, and `FADE`.
8. `SHARP` and `GRAIN`, on the finished print.

Steps 3 to 7 are baked into a table of 17 x 17 x 17 colors, so they cost the camera nothing per photo, however much there is in them.

**`LAYERS` or `MIX`?** In a film, the layer for red also sees some green light, and the other layers overlap as well. That happens to the light, before the film has made tones of it, and `LAYERS` does the same. `MIX` comes later, on the tones of the print: it stands for what the layers and their dyes do to each other. For a color film, begin with `LAYERS`, then `MIX` and the curves. The hue words are for what is left.

## A new word

If a film needs something that no word can say:

1. Teach the engines of all cameras first, in a way that changes nothing for films without the word.
2. Add it to `camera/films.py` and to the table above.
3. Then use it. A camera whose engine doesn't know a word refuses the film in its tests and keeps the ones it has.
