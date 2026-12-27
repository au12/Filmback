"""film.py - a real color film as numbers: what its layers see, how they hold each other back, its dyes.

What a film does to colors, with its tones taken out. The numbers are the makers' own, from their data sheets:
data/LICENSE.md. How strongly the layers hold each other back is in no data sheet; it is an estimate, one number
a film, in films.json.

GPL-2.0-or-later. Part of Filmback.
"""
import json
import os

import numpy as np

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
W = np.arange(380, 781, 5.)                 # nanometers
GRAY, MIDDLE = .184, .125                   # a gray card, and where it lies in the engine's light

# ---------------------------------------------------------------- light and the eye

# CIE daylight components every 10 nm, 380 to 780
_S = np.array([
    [63.4, 65.8, 94.8, 104.8, 105.9, 96.8, 113.9, 125.6, 125.5, 121.3, 121.3, 113.5, 113.1, 110.8, 106.5, 108.8, 105.3, 104.4, 100, 96, 95.1, 89.1,
     90.5, 90.3, 88.4, 84, 85.1, 81.9, 82.6, 84.9, 81.3, 71.9, 74.3, 76.4, 63.3, 71.7, 77, 65.2, 47.7, 68.6, 65],
    [38.5, 35, 43.4, 46.3, 43.9, 37.1, 36.7, 35.9, 32.6, 27.9, 24.3, 20.1, 16.2, 13.2, 8.6, 6.1, 4.2, 1.9, 0, -1.6, -3.5, -3.5, -5.8, -7.2, -8.6,
     -9.5, -10.9, -10.7, -12, -14, -13.6, -12, -13.3, -12.9, -10.6, -11.6, -12.2, -10.2, -7.8, -11.2, -10.4],
    [3, 1.2, -1.1, -.5, -.7, -1.2, -2.6, -2.9, -2.8, -2.6, -2.6, -1.8, -1.5, -1.3, -1.2, -1, -.5, -.3, 0, .2, .5, 2.1, 3.2, 4.1, 4.7, 5.1, 6.7, 7.3,
     8.6, 9.8, 10.2, 8.3, 9.6, 8.5, 7, 7.6, 8, 6.7, 5.2, 7.4, 6.8]])


def daylight(t):
    x = -4.607e9 / t**3 + 2.9678e6 / t**2 + 99.11 / t + .244063
    y = -3 * x * x + 2.87 * x - .275
    m = .0241 + .2562 * x - .7341 * y
    return np.interp(W, np.arange(380, 781, 10), _S[0] + (-1.3515 - 1.7703 * x + 5.9114 * y) / m * _S[1] + (.03 - 31.4424 * x + 30.0717 * y) / m * _S[2])


def lamp(t):
    return (560 / W)**5 * (np.exp(1.4388e7 / (t * 560)) - 1) / (np.exp(1.4388e7 / (t * W)) - 1) * 100


LIGHT = {"DAYLIGHT": daylight(5503), "TUNGSTEN": lamp(3200)}


def _hump(m, a, b):
    return np.exp(-.5 * ((W - m) * np.where(W < m, a, b))**2)


# the eye of the CIE's standard observer, after Wyman, Sloan and Shirley 2013
EYE = np.stack([.362 * _hump(442, .0624, .0374) + 1.056 * _hump(599.8, .0264, .0323) - .065 * _hump(501.1, .0490, .0382),
                .821 * _hump(568.8, .0213, .0247) + .286 * _hump(530.9, .0613, .0322),
                1.217 * _hump(437, .0845, .0278) + .681 * _hump(459, .0385, .0725)], 1)
XYZ2RGB = np.array([[3.2404542, -1.5371385, -.4985314], [-.9692660, 1.8760108, .0415560], [.0556434, -.2040259, 1.0572252]])
RGB2XYZ = np.linalg.inv(XYZ2RGB)
WHITE = RGB2XYZ.sum(1)
BRADFORD = np.array([[.8951, .2664, -.1614], [-.7502, 1.7135, .0367], [.0389, -.0685, 1.0296]])


def scene(things, light, stops=0.):
    """What a camera without faults sees of these reflectances, white balanced: linear sRGB, a gray card at .125."""
    n = (light @ EYE)[1]
    to = np.linalg.inv(BRADFORD) @ np.diag((BRADFORD @ WHITE) / (BRADFORD @ (light @ EYE / n))) @ BRADFORD
    return (things * light) @ EYE / n @ to.T @ XYZ2RGB.T * (MIDDLE / GRAY) * 2.**stops


def camera(things, light, stops=0.):
    """The same as the engine gets it: nothing below zero."""
    return np.maximum(scene(things, light, stops), 0).astype(np.float32)


# ---------------------------------------------------------------- film

# Row: the layer that lets go of an inhibitor while it develops, red first. Column: the layer it holds back.
# Shape after public work on couplers; its strength is what differs from film to film.
HOLD = np.array([[.341, .355, .305], [.154, .324, .358], [.171, .225, .273]])
BANDS = np.stack([np.exp(-.5 * ((W - c) / 12)**2) for c in (650, 535, 450)], 1)     # a scanner's red, green and blue
BANDS /= BANDS.sum(0)
STOPS = np.arange(-7, 6.01, .25)


class Film:
    def __init__(self, data, hold=1.):
        with open(os.path.join(DATA, data + ".json"), encoding="utf-8") as f:
            d = json.load(f)
        self.negative = d["type"] == "negative"
        self.sees = 10**np.array(d["log_sensitivity"], float)           # 81 wavelengths x 3 layers
        self.dyes, self.base = np.array(d["dyes"], float), np.array(d["base"], float)
        self.x, self.curve = np.array(d["log_exposure"], float), np.array(d["dye_amount"], float)
        self.hold = HOLD * (hold if self.negative else -.5 * hold)      # reversal: what develops first takes from the slide

    def develop(self, e):
        curve = [np.maximum.accumulate(self.x - self.curve @ self.hold[:, i] + 1e-6 * np.arange(len(self.x))) for i in range(3)]
        amount = np.stack([np.interp(e[:, i], self.x, self.curve[:, i]) for i in range(3)], 1)
        for _ in range(12):
            held = amount @ self.hold
            amount = .5 * amount + .5 * np.stack([np.interp(e[:, i] - held[:, i], curve[i], self.curve[:, i]) for i in range(3)], 1)
        return amount

    def scan(self, things, light, stops=0.):
        """What a scanner reads through the film, in densities."""
        e = np.log10(np.maximum((things * light) @ self.sees, 1e-12) / ((GRAY * light) @ self.sees)) + np.asarray(stops) * np.log10(2)
        return -np.log10(10**-(self.base + self.develop(e) @ self.dyes.T) @ BANDS)

    def colors(self, things, light):
        """What the film makes of these things, with its tones taken out: for each of red, green and blue, how bright a
        gray would have to be to look the same on this film. As light for the engine."""
        sign = 1 if self.negative else -1
        grays = sign * self.scan(np.full((len(STOPS), len(W)), GRAY), light, STOPS[:, None])
        got = sign * self.scan(things, light)
        out = [np.interp(got[:, i], np.maximum.accumulate(grays[:, i] + 1e-6 * np.arange(len(STOPS))), STOPS) for i in range(3)]
        return (MIDDLE * 2.**np.stack(out, 1)).astype(np.float32)

    def layers(self, things, light):
        """LAYERS of a recipe: how much of the scene's red, green and blue each layer sees, in percent."""
        rgb, rows = scene(things, light) / MIDDLE, []
        sees = (things * light) @ self.sees / ((GRAY * light) @ self.sees)
        for i in range(3):
            weight = 1 / np.maximum(sees[:, i], .05)[:, None]
            a = np.stack([rgb[:, 0] - rgb[:, 2], rgb[:, 1] - rgb[:, 2]], 1)
            r, g = np.linalg.lstsq(a * weight, (sees[:, i] - rgb[:, 2]) * weight[:, 0], rcond=None)[0]
            r, g = round(100 * r), round(100 * g)
            rows += [r, g, 100 - r - g]
        return rows


def patches():
    """The things to look at: names, reflectances, how much each counts."""
    with open(os.path.join(DATA, "patches.json"), encoding="utf-8") as f:
        d = json.load(f)
    return [p["name"] for p in d["patches"]], np.array([p["reflects"] for p in d["patches"]], float), np.array([p["weight"] for p in d["patches"]], float)
