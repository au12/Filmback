/* Do the cameras' engines make the same prints in the browser as in the camera? And do the
 * page's own parts do their work?
 *     node lab/test.mjs print SITE CAMERA RAW FILM.FLM PRINT.JPG SEED [EV WB EVEN STAMP SIZE]
 *     node lab/test.mjs page SITE RAW-5D RAW-R PRINT.JPG
 * PRINT.JPG comes from the camera's own fbdev, which its tests hold to the camera, dot for dot.
 * page: the parts of the page that need no browser. PRINT.JPG is from RAW-R.
 * GPL-2.0-or-later. Part of Filmback. */
import { readFileSync, readdirSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
import { resolve } from "node:path";
const [, , what, site, ...args] = process.argv;
globalThis.fetch = async (f) => { const b = readFileSync(site + "/" + f.split("?")[0]); return { arrayBuffer: async () => b.buffer.slice(b.byteOffset, b.byteOffset + b.length), json: async () => JSON.parse(b), text: async () => b.toString() }; };
globalThis.ImageData = class { constructor(data, width, height) { Object.assign(this, { data, width, height }); } };
globalThis.matchMedia = () => ({ matches: false });
const part = (n) => { const [f, q] = n.split("?"); return import(pathToFileURL(resolve(site, f)).href + (q ? "?" + q : "")); };
/* the names as the page itself asks for them, or there would be two of each */
const stamped = (n) => (readFileSync(site + "/lab.js", "utf8").match(new RegExp(n.replace(".", "\\.") + "\\?\\d+")) || [n])[0];
const { engine } = await part(stamped("engine.js")), { CAMERAS, cameraOf } = await part(stamped("cameras.js"));
const load = (f) => new Uint8Array(readFileSync(f));
/* the picture: from the start-of-scan on. In front of it are the notes. */
const scan = (b) => Buffer.from(b).subarray(Buffer.from(b).lastIndexOf(Buffer.from([0xFF, 0xDA])));

if (what === "print") {
  const [camera, raw, film, print, seed, ev = 0, wb = 0, even = 0, stamp = 0, size = 0] = args, e = await engine(CAMERAS[camera]), t = Date.now();
  const got = e.develop(load(raw), readFileSync(film, "utf8"), { ev: +ev, wb: +wb, even: +even, stamp: +stamp, size: +size }, +seed), want = readFileSync(print);
  const same = scan(got).equals(scan(want));
  console.log(same ? "the same" : "DIFFERENT", got.length, want.length, Date.now() - t + " ms");
  process.exit(same ? 0 : 1);
}

let bad = 0; const check = (ok, name, more = "") => { if (!ok) { bad++; console.log("  FAILED:", name, more); } };
const [raw5, rawR, print] = args, raws = { "5dc": load(raw5), eosr: load(rawR) };
const { read, write, blank, toLink, fromLink } = await part(stamped("recipe.js")), { sift, about, zip } = await part(stamped("roll.js")), { modelOf, dateOf, notesFor } = await part(stamped("exif.js"));
const engines = {}; for (const id in CAMERAS) engines[id] = await engine(CAMERAS[id]);
const e = Object.values(engines)[0];

/* a film stays the film it is through the page, in a file and in a link */
const films = readdirSync(site + "/films").filter((f) => f.endsWith(".FLM"));
for (const f of films) {
  const text = readFileSync(`${site}/films/${f}`, "utf8"), film = read(text), a = Buffer.from(e.label(text, 256, 120).data), b = Buffer.from(e.label(write(film), 256, 120).data);
  check(a.equals(b), `${f}: the same cartridge after the page has read it`);
  check(write(read(write(film))) === write(film) && write(fromLink(toLink(film))) === write(film), `${f}: the same film from a link`);
  check(new Set(a).size > 3, `${f}: there is something on its label`);
}
check(read("NAME A\nWORDS b c\nACCENT3 1 2 3\n").words === "b c" && blank().accent3.length === 3, "the words on a label and its third color");
{ const text = "NAME A\nLAYERS 79 19 2 3 88 9 3 4 93\nMIX 110 -5 -5 0 100 0 0 0 100\n", film = read(text), again = read(write(film));
  check(film.layers.join() === "79,19,2,3,88,9,3,4,93" && again.layers.join() === film.layers.join() && again.mix.join() === film.mix.join() && !write(read("NAME A\n")).includes("LAYERS"), "what the film's layers see stays in the recipe", write(film)); }

const gold = readFileSync(site + "/films/GOLD200.FLM", "utf8"), colors = {};
for (const [id, e] of Object.entries(engines)) {
  const c = CAMERAS[id], raw = raws[id];
  /* what every engine answers: docs/film-lab.md */
  const need = "lab_api lab_wide lab_print_room lab_seed lab_room lab_keep lab_clear lab_film lab_opts lab_develop lab_look lab_looked_w lab_looked_h lab_turned lab_date lab_error lab_label lab_meter lab_lighter lab_colors lab_grain lab_light lab_glow lab_stamp".split(" ").filter((f) => typeof e.core[f] !== "function");
  check(!need.length, `${id}: every function is there`, need);
  check(c.sizes.every((s, i) => e.core.lab_wide(i) === s.w && Math.round(s.w * 2 / 3) === s.h) && !e.core.lab_wide(c.sizes.length), `${id}: the sizes are the ones it names`);
  check(c.models.every((m) => cameraOf(m) === id) && cameraOf(modelOf(raw)) === id, `${id}: its raws are known`, modelOf(raw));
  /* every word that a film uses is known to it: such a line without numbers is a mistake */
  const line = (t) => { const b = new TextEncoder().encode(t); e.memory().set(b, e.textAt); e.memory()[e.textAt + b.length] = 0; return e.core.lab_film(e.textAt, b.length); };
  const words = new Set(films.flatMap((f) => readFileSync(`${site}/films/${f}`, "utf8").split("\n").filter((l) => /^[A-Z]/.test(l)).map((l) => l.split(/\s/)[0])));
  for (const w of words) if (!/^(NAME|DESC|MAKER|WORDS|WB|KIND)$/.test(w)) check(line(`NAME A\n${w} x\n`) === 2, `${id}: it knows ${w}`);
  /* the small picture: the plain one with the film on top is what the camera shows */
  const small = e.look(raw, "NAME Plain\n", {}), want = e.look(raw, gold, {});
  check(/^20\d\d:\d\d:\d\d \d\d:\d\d:\d\d$/.test(e.date()) && e.turned() === 1 && small.width === 240, `${id}: when a raw was taken`, e.date());
  e.film(gold); const W = small.width, H = small.height, at = e.core.lab_room(Math.max(W * H, 9600) * 4); e.memory().set(small.data, at); e.core.lab_colors(at, at, W * H);
  const got = e.pixels(at, W, H).data; let off = 0; for (let i = 0; i < got.length; i++) off += Math.abs(got[i] - want.data[i]); off /= got.length;
  check(off < 3, `${id}: the small pictures change films like the camera's`, off);
  /* lighter and darker, and the date */
  const fill = (v) => e.memory().fill(v, at, at + 9600 * 4), mean = () => { const d = e.pixels(at, 120, 80).data; let s = 0; for (let i = 0; i < d.length; i += 4) s += d[i]; return s / 9600; };
  fill(120); e.core.lab_lighter(at, 9600, 100); const up = mean(); fill(120); e.core.lab_lighter(at, 9600, -100); const down = mean();
  check(up > 150 && down < 95, `${id}: lighter is lighter, darker is darker`, [up, down]);
  fill(up); e.core.lab_lighter(at, 9600, -100); check(Math.abs(mean() - 120) < 2.5, `${id}: and back again`, mean());
  fill(20); check(e.core.lab_meter(at, 120, 80) > 60, `${id}: a dark photo is evened out`); fill(118); check(Math.abs(e.core.lab_meter(at, 120, 80)) < 20, `${id}: a good one isn't`, e.core.lab_meter(at, 120, 80));
  const dated = (turned, w, h) => { const n = w * h, p = e.core.lab_room(n * 4), big = e.bigness(w, h); e.film(gold); e.memory().fill(16, p, p + n * 4); e.expose(p, w, h, { stamp: 1, grain: false, glow: false }, { big, all: [w * big, h * big], date: "1998:12:24 10:00:00", turned }); const d = e.pixels(p, w, h).data; let x = 0, y = 0, k = 0; for (let i = 0; i < n; i++) if (d[i * 4] > 110) { x += i % w; y += (i / w) | 0; k++; } return [x / k / w, y / k / h, k]; };
  { const [x, y, n] = dated(1, 624, 416); check(x > 0.75 && y > 0.85 && n > 100, `${id}: the date is at the bottom right`, [x, y, n]); }
  { const [x, y, n] = dated(6, 416, 624); check(x < 0.15 && y > 0.75 && n > 100, `${id}: upright, it is where a film camera had it`, [x, y, n]); }
  { const [x, y, n] = dated(8, 416, 624); check(x > 0.85 && y < 0.25 && n > 100, `${id}: and the other way up`, [x, y, n]); }
  /* all films on a ramp of colors */
  const N = 17 ** 3, ramp = new Uint8Array(N * 4); for (let i = 0; i < N; i++) ramp.set([(i % 17) * 15.9, ((i / 17 | 0) % 17) * 15.9, (i / 289 | 0) * 15.9, 255], i * 4);
  const p = e.core.lab_room(N * 4); colors[id] = films.map((f) => { e.film(readFileSync(`${site}/films/${f}`, "utf8")); e.memory().set(ramp, p); e.core.lab_colors(p, p, N); return Buffer.from(e.memory().slice(p, p + N * 4)).toString("base64"); });
}
/* "Same colors", says the page */
{ const [a, ...more] = Object.values(colors); check(more.every((b) => a.every((x, i) => x === b[i])), "a finished picture gets the same colors from every camera"); }
{ let no = ""; try { engines["5dc"].develop(raws.eosr, gold, {}, 1); } catch (x) { no = x.message; } check(no, "a raw doesn't go through another camera's engine", no); }

/* the notes of a print: the date and the camera, but not who it belongs to */
const from = load(print), n = notesFor(from, 100, 50); check(dateOf(from) === (engines.eosr.look(raws.eosr, gold, {}), engines.eosr.date()) && n && n[0] === 0xFF, "the date in a finished picture", dateOf(from));
{ const jpeg = new Uint8Array([0xFF, 0xD8, ...n, 0xFF, 0xD9]), again = notesFor(jpeg, 100, 50); check(dateOf(jpeg) === dateOf(from) && again && Buffer.from(again).equals(Buffer.from(n)), "and it is still there in the print of a print"); }
{ /* a picture whose notes say who owns the camera, its number, and where it was */
  const parts = [], u16 = (v) => [v & 255, v >> 8], u32 = (v) => [...u16(v & 65535), ...u16(v >>> 16)], text = (s) => [...Buffer.from(s + "\0")];
  const dir = (at, list) => { let far = at + 6 + list.length * 12; const head = [...u16(list.length)], body = []; for (const [tag, type, count, v] of list) { head.push(...u16(tag), ...u16(type), ...u32(count)); if (v.length > 4) { head.push(...u32(far)); const w = v.length & 1 ? [...v, 0] : v; body.push(...w); far += w.length; } else head.push(...v, ...Array(4 - v.length).fill(0)); } return [...head, 0, 0, 0, 0, ...body]; };
  const t = (tag, s) => [tag, 2, s.length + 1, text(s)];
  const main = (a, b) => dir(8, [t(0x10F, "Canon"), t(0x110, "Canon EOS 5D"), [0x112, 3, 1, u16(6)], t(0x13B, "Jane Owner"), t(0x8298, "Jane Owner"), [0x8769, 4, 1, u32(a)], [0x8825, 4, 1, u32(b)]]), taken = (at) => dir(at, [t(0x9003, "2020:01:02 03:04:05"), [0x927C, 7, 12, text("SERIAL12345")], t(0xA430, "Jane Owner"), t(0xA431, "SERIAL12345"), t(0xA434, "EF50mm f/1.8")]), place = (at) => dir(at, [t(1, "N"), [2, 5, 3, [...u32(48), ...u32(1), ...u32(8), ...u32(1), ...u32(0), ...u32(1)]]]);
  const a = 8 + main(0, 0).length, b = a + taken(a).length, tiff = [0x49, 0x49, 42, 0, 8, 0, 0, 0, ...main(a, b), ...taken(a), ...place(b)], app = [0x45, 0x78, 0x69, 0x66, 0, 0, ...tiff];
  const got = notesFor(new Uint8Array([0xFF, 0xD8, 0xFF, 0xE1, (app.length + 2) >> 8, (app.length + 2) & 255, ...app, 0xFF, 0xD9]), 300, 200), s = Buffer.from(got || []).toString("latin1");
  check(/2020:01:02 03:04:05/.test(s) && /EF50mm/.test(s) && /Canon EOS 5D/.test(s) && got.indexOf(48) > 0, "camera, lens, date and place stay", s.length);
  check(!/Jane|SERIAL/.test(s), "who owns the camera doesn't go into the print");
  writeFileSync(site + "/../notes.jpg", Buffer.concat([Buffer.from([0xFF, 0xD8]), Buffer.from(got || []), Buffer.from(from).subarray(from.length > 4 ? 2 : 0)]));
}
check(dateOf(new Uint8Array(50)) === "" && notesFor(from.subarray(0, 60), 1, 1) === null, "a file that is cut off doesn't matter");
check(modelOf(new Uint8Array(0)) === "" && modelOf(raws.eosr.subarray(0, 40)) === "" && modelOf(raws["5dc"].subarray(0, 20)) === "", "nor a raw that is cut off");

/* which files are photos, and whose */
const f = (at, b = new Uint8Array(0)) => Object.assign(new Blob([b]), { name: at.split("/").pop(), at });
const other = (b, from, to) => { const c = b.slice(), i = Buffer.from(c).indexOf(from); c.set(Buffer.from(to.padEnd(from.length, "\0")), i); return c; };
const five = raws["5dc"].slice(0, 70000), r = raws.eosr.slice(0, 70000), rp = other(r, "Canon EOS R\0", "Canon EOS RP");
const card = await sift([f("/DCIM/100CANON/IMG_0010.CR3", r), f("/DCIM/100CANON/IMG_0002.CR2", five), f("/DCIM/100CANON/IMG_0002.JPG"), f("/DCIM/100CANON/._IMG_0002.CR3", r), f("/DCIM/ROLL0001/IMG_0002.JPG"), f("/FILMBACK/LOG1.TXT"), f("/DCIM/100CANON/IMG_0003.JPG"), f("/DCIM/100CANON/IMG_0004.CR3", rp), f("/DCIM/100CANON/IMG_0004.JPG"), f("/DCIM/100CANON/IMG_0005.CR3", rp), f("/DCIM/100CANON/DSC_0006.NEF")]);
check(card.photos.map((p) => `${p.name} ${p.camera || "-"}`).join(", ") === "IMG_0002.CR2 5dc, IMG_0003.JPG -, IMG_0004.JPG -, IMG_0010.CR3 eosr", "a whole card, from two cameras: raws once, no prints, nothing else", card.photos.map((p) => p.name));
check(card.instead === 1 && card.left.map((x) => x.name).join() === "DSC_0006.NEF,IMG_0005.CR3", "a JPEG stands in for a raw that nobody can develop", JSON.stringify(card.left));
check(/^One raw is from a camera that has no Filmback\. The JPEG beside it takes its place\. 2 raws are left out, from EOS RP, which has no Filmback/.test(about(card)), "and the page says so", about(card));
check(about(await sift([f("IMG_1.CR3", rp)])) === "IMG_1.CR3 is from an EOS RP, which has no Filmback. A JPEG of it works.", "a raw from another Canon is told apart", about(await sift([f("IMG_1.CR3", rp)])));
check(about(await sift([f("IMG_1.CR2")])) === "IMG_1.CR2 can't be read." && about(await sift([f("a.NEF")])) === "a.NEF is from a camera that has no Filmback. A JPEG of it works.", "and one that says nothing");
const copied = await sift([f("/Photos/IMG_0002.CR3", r), f("/Photos/IMG_0002.JPG"), f("/Photos/FB_0002.JPG"), f("/Photos/FB2_0002.JPG"), f("/Photos/_FB_0002.JPG"), f("/Photos/100F0002.JPG"), f("/Photos/FB_0007.JPG")]);
check(copied.photos.map((p) => p.name).join() === "FB_0007.JPG,IMG_0002.CR3", "prints copied beside their raws stay out", copied.photos.map((p) => p.name));
const seedOf = async (at, b, id) => engines[id].seed((await sift([f(at, b)])).photos[0].seed);
check(await seedOf("/DCIM/101CANON/IMG_0004.CR3", r, "eosr") === 101 * 10000 + 4 && await seedOf("/DCIM/101CANON/_MG_0004.CR2", five, "5dc") === 101 * 20000 + 9, "each camera's own grain for each photo");

/* the zip: other programs read it too, lab/test.py sees to that */
const crc = (b) => { let c = -1; for (const v of b) { c ^= v; for (let k = 0; k < 8; k++) c = c & 1 ? (c >>> 1) ^ 0xEDB88320 : c >>> 1; } return (c ^ -1) >>> 0; };
const files = ["one", "two and more"].map((t, i) => { const b = Buffer.from(t); return { name: `Gold 200/IMG_000${i}.JPG`, blob: new Blob([b]), crc: crc(b), size: b.length }; });
writeFileSync(site + "/../web.zip", Buffer.from(await zip(files).arrayBuffer()));
process.exit(bad ? 1 : 0);
