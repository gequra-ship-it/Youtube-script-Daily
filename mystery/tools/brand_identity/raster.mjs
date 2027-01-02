// plain dots of batch calls, no light: a figure or a hand of the film as it is drawn, on a key colour
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
import { encodePNG } from '../../pixelcore/scripts/lib/png.mjs';
export const HERE = path.dirname(fileURLToPath(import.meta.url)), SETS = pathToFileURL(path.join(HERE, '../../pixelcore/sets')).href + '/';
export function canvas(w, h, bg = 0xff00ff) {
  const d = new Uint32Array(w * h).fill(bg), set = (x, y, c) => { if (x >= 0 && y >= 0 && x < w && y < h) d[y * w + x] = c; };
  const b = { style: () => b, px: (x, y, c) => b.rect(x, y, 1, 1, c),
    rect(x, y, ww, hh, c) { x = Math.round(x); y = Math.round(y); for (let j = 0; j < hh; j++) for (let i = 0; i < ww; i++) set(x + i, y + j, c); return b; },
    line(x0, y0, x1, y1, t, c) { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1), q = Math.floor(t / 2); for (let i = 0; i <= n; i++) b.rect(Math.round(x0 + (x1 - x0) * i / n) - q, Math.round(y0 + (y1 - y0) * i / n) - q, t, t, c); return b; },
    circle(x, y, r, c) { for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) if (i * i + j * j <= r * r + 0.5) set(Math.round(x) + i, Math.round(y) + j, c); return b; } };
  return { w, h, d, r: { batch: b, time: 0, fx: null, lights: [], addLight() {}, camera: { x: 0, y: 0 } } };
}
export function png(c, name) { const D = new Uint8Array(c.w * c.h * 4); for (let i = 0; i < c.d.length; i++) { const v = c.d[i]; D[i * 4] = v >> 16 & 255; D[i * 4 + 1] = v >> 8 & 255; D[i * 4 + 2] = v & 255; D[i * 4 + 3] = 255; } fs.writeFileSync(path.join(HERE, 'parts', name), encodePNG({ width: c.w, height: c.h, data: D })); }
