// @ts-check
// dots — A SHEET OF DOTS for drawn people: every shape on it is flat and given by hand, as corners on whole dots or as rows of letters. A letter is a colour (the palette of who is
// drawn says which), '.' and ' ' leave what is there, '_' takes it away. Nothing here knows of light, of a third dimension or of a scale.

/** A sheet of w × h dots whose corner lies at (ox, oy) of the drawing. @param {number} w @param {number} h @param {number} [ox] @param {number} [oy] */
export function sheet(w, h, ox = 0, oy = 0) {
  const d = new Uint8Array(w * h); let dx = 0, dy = 0, flip = 0;
  const put = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ c, /** @type {string} */ on) => { x = (flip ? flip - x : x) + dx - ox; y += dy - oy; if (x < 0 || y < 0 || x >= w || y >= h) return; const i = y * w + x; if (on && !on.includes(String.fromCharCode(d[i] || 46))) return; d[i] = c === 46 || c === 95 ? 0 : c; };
  /** dots of a straight line, ends included */
  const each = (/** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ x1, /** @type {number} */ y1, /** @type {(x: number, y: number) => void} */ f) => {
    const ax = Math.abs(x1 - x0), ay = Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1; let e = ax - ay;
    for (;;) { f(x0, y0); if (x0 === x1 && y0 === y1) return; const q = 2 * e; if (q > -ay) { e -= ay; x0 += sx; } if (q < ax) { e += ax; y0 += sy; } }
  };
  const S = {
    w, h, ox, oy, d,
    /** everything from here on stands dx, dy dots off; flip: 2 × the column it is mirrored at @param {number} x @param {number} y */ at(x = 0, y = 0, m = 0) { dx = x; dy = y; flip = m; return S; },
    clear() { d.fill(0); return S; },
    /** a flat shape with these corners [x, y, x, y …]; on: only over dots of these colours @param {string} c @param {number[]} p @param {string} [on] */
    poly(c, p, on = '') {
      const q = c.charCodeAt(0), n = p.length >> 1, seen = on ? new Set() : null, set = (/** @type {number} */ x, /** @type {number} */ y) => { if (seen) { const k = x * 4096 + y; if (seen.has(k)) return; seen.add(k); } put(x, y, q, on); };
      let lo = 1e9, hi = -1e9; for (let i = 0; i < n; i++) { lo = Math.min(lo, p[2 * i + 1]); hi = Math.max(hi, p[2 * i + 1]); }
      for (let y = lo; y <= hi; y++) {
        /** @type {number[]} */ const xs = [];
        for (let i = 0, j = n - 1; i < n; j = i++) { const ya = p[2 * i + 1], yb = p[2 * j + 1]; if (ya > y !== yb > y) xs.push(p[2 * i] + ((y - ya) / (yb - ya)) * (p[2 * j] - p[2 * i])); }
        xs.sort((a, b) => a - b); for (let k = 0; k + 1 < xs.length; k += 2) for (let x = Math.ceil(xs[k]); x <= Math.floor(xs[k + 1]); x++) set(x, y);
      }
      for (let i = 0, j = n - 1; i < n; j = i++) each(p[2 * j], p[2 * j + 1], p[2 * i], p[2 * i + 1], set);
      return S;
    },
    /** a line of one dot through these points @param {string} c @param {number[]} p @param {string} [on] */
    line(c, p, on = '') { const q = c.charCodeAt(0); for (let i = 0; i + 3 < p.length; i += 2) each(p[i], p[i + 1], p[i + 2], p[i + 3], (x, y) => put(x, y, q, on)); return S; },
    /** @param {string} c @param {number} x @param {number} y @param {number} a @param {number} b @param {string} [on] */
    box(c, x, y, a = 1, b = 1, on = '') { const q = c.charCodeAt(0); for (let j = 0; j < b; j++) for (let i = 0; i < a; i++) put(x + i, y + j, q, on); return S; },
    /** rows of letters with their corner at x, y; '_' takes a dot away @param {number} x @param {number} y @param {string} rows split by / @param {string} [on] */
    stamp(x, y, rows, on = '') { const L = rows.split('/'); for (let j = 0; j < L.length; j++) for (let i = 0; i < L[j].length; i++) { const c = L[j][i]; if (c !== ' ' && c !== '.') put(x + i, y + j, c === '_' ? 46 : c.charCodeAt(0), on); } return S; },
    /** dots of one colour become another, within rows y0..y1 @param {string} a @param {string} b */
    swap(a, b, y0 = -1e9, y1 = 1e9) { const p = a.charCodeAt(0), q = b.charCodeAt(0); for (let y = Math.max(0, y0 - oy); y < Math.min(h, y1 - oy + 1); y++) for (let x = 0; x < w; x++) if (d[y * w + x] === p) d[y * w + x] = q; return S; },
    /** another sheet laid over this one @param {any} o */
    lay(o, x = 0, y = 0) { for (let j = 0; j < o.h; j++) for (let i = 0; i < o.w; i++) { const c = o.d[j * o.w + i]; if (c) put(i + o.ox + x, j + o.oy + y, c, ''); } return S; },
    /** [x, y, n, letter …] row by row; m: mirrored at the column 0 @param {boolean} [m] @returns {number[]} */
    runs(m = false) {
      /** @type {number[]} */ const R = [];
      for (let y = 0; y < h; y++) for (let x = 0; x < w;) { const c = d[y * w + x]; if (!c) { x++; continue; } let n = 1; while (x + n < w && d[y * w + x + n] === c) n++; R.push(m ? -(x + ox + n - 1) : x + ox, y + oy, n, c); x += n; }
      return R;
    },
    text() { let s = ''; for (let y = 0; y < h; y++) { for (let x = 0; x < w; x++) s += String.fromCharCode(d[y * w + x] || 46); s += '\n'; } return s; },
  };
  return S;
}
