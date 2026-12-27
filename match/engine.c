/* The color math of a camera's own engine, for match.py: light in linear sRGB (1 = the sensor is full, .125 = middle
 * gray) to the finished print, 0 to 255. The camera bakes the same into a table of 17 x 17 x 17 colors. match.py
 * compiles this with the engine of a camera's repository. GPL-2.0-or-later. Part of Filmback. */
#include "bake.c"

int film_colors(const char *text, int length, const float *in, int n, float *out)
{
    static look k;
    static fb_film f;
    int bad, i, j;
    if (fb_film_parse(text, (uint32_t)length, &f, &bad)) return bad ? bad : -1;
    k.f = &f;
    for (i = 0; i < 3; i++)
        for (j = 0; j < 3; j++) k.m[i][j] = i == j;
    set_contrast(&k, f.contrast);
    recipe(&k, &f);
    if (k.overlap) memcpy(k.m, k.layers, sizeof k.m);
    for (i = 0; i < n; i++) film_color(&k, in + i * 3, out + i * 3);
    return 0;
}
