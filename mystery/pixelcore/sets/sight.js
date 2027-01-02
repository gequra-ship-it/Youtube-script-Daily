// @ts-check
// Sight: what a camera really sees of a thing, before a pixel is drawn.
//
//   const sight = surveyPlace({ ... });           // builds the place once more without light or paint to look at (10 to 400 ms)
//   sight.look(mark, { camX, camY, zoom, focusX, focusY }, t) -> { seen, inside, px, near, middle }
//   sight.shot(shot, marks) -> { ok, q, lost, why }   // the same over a whole shot, and a verdict
//
//   seen    share of the thing that is in the picture and that nothing nearer covers
//   near    share of the picture that dark things close to the lens take · middle: the same for the middle third
//
// A mark that is only a point ([x, y]) is looked up: a door or a window of the place near it, or whatever stands there, gives it its true
// place and size; where nothing stands it is `bare`, and nobody shows it from near.

/** what a picture has to show, and how much near things may take of it */
export const SIGHT = Object.freeze({ seen: 0.6, lost: 0.34, near: 0.3, middle: 0.13 });
/** a name that means a way in or out */
const WAY = /^(door|window|corridor|gate|hatch|threshold|doorway|entrance|exit)/i, WINDOW = /^window/i;
const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);

/** the faces of a space that can cover something, with their bounds @param {any[]} surfs */
function indexOf(surfs) {
  const out = [];
  for (const s of surfs) {
    if (s.flat && s.p0[1] < 0.05) continue;                                               // (a floor covers nothing that stands on it)
    let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity;
    for (const [u, v] of s.poly) { const x = s.p0[0] + s.eu[0] * u + s.ev[0] * v, z = s.p0[2] + s.eu[2] * u + s.ev[2] * v; if (x < x0) x0 = x; if (x > x1) x1 = x; if (z < z0) z0 = z; if (z > z1) z1 = z; }
    out.push({ s, x0, x1, z0, z1 });
  }
  return out.sort((a, b) => a.z0 - b.z0);
}
const inPoly = (/** @type {number[][]} */ P, /** @type {number} */ u, /** @type {number} */ v) => { let on = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > v) !== (P[j][1] > v) && u < ((P[j][0] - P[i][0]) * (v - P[i][1])) / (P[j][1] - P[i][1]) + P[i][0]) on = !on; return on; };

/**
 * @param {{ space: any, surface?: any, holes?: any[], W?: number, H?: number, playW: number, x0?: number, folk?: (t: number) => { id: string, x: number, y: number, w: number, h: number, depth: number, par: number }[] }} o
 *   space: the place, built, not baked · surface: the picture painted in the hero's lane · holes: [{ kind, x, y, z, w, h }] metres · folk: who stands where
 */
export function createSight(o) {
  const { space, surface = null } = o, X0 = o.x0 ?? 0, X1 = X0 + o.playW, W = o.W ?? 480, H = o.H ?? 270, { f, ppm, lane, horizon: hy, eye: eye0 } = space, all = indexOf(space.surfs), minZ = lane * 0.13;
  /** is there something nearer than `far` on this px of the picture? @param {any[]} list @param {number} cx @param {number} eye @param {number} sx @param {number} sy @param {number} far */
  const covered = (list, cx, eye, sx, sy, far) => {
    const rx = (sx - W / 2) / f, ry = (hy - sy) / f;
    for (const q of list) {
      if (q.z0 >= far) break;
      const { s } = q, n = s.n, k = n[0] * (s.p0[0] - cx) + n[1] * (s.p0[1] - eye) + n[2] * s.p0[2], d = n[0] * rx + n[1] * ry + n[2];
      if ((s.cull && k >= 0) || Math.abs(d) < 1e-9) continue;
      const Z = k / d; if (Z <= minZ || Z >= far) continue;
      const X = cx + Z * rx - s.p0[0], Y = eye + Z * ry - s.p0[1], z = Z - s.p0[2], u = X * s.eu[0] + Y * s.eu[1] + z * s.eu[2], v = X * s.ev[0] + Y * s.ev[1] + z * s.ev[2];
      if (u < 0 || v < 0 || u > s.U || v > s.V || !inPoly(s.poly, u, v)) continue;
      if (s.spr) { const p = s.spr, tx = Math.floor(u * p.s + 1e-3), ty = p.h - 1 - Math.floor(v * p.s + 1e-3); if (tx < 0 || ty < 0 || tx >= p.w || ty >= p.h || p.pb.aux[(ty * p.w + tx) * 4] === 0) continue; } else if (typeof s.cut === 'function' && !s.cut(u, v, f / Z)) continue;
      return true;
    }
    return false;
  };
  const painted = (/** @type {number} */ x, /** @type {number} */ y) => { const i = Math.round(x), j = Math.round(y); return Boolean(surface && i >= 0 && j >= 0 && i < surface.w && j < surface.h && surface.aux[(j * surface.w + i) * 4] !== 0); };
  /** what lies before `far` and may be in this picture @type {Map<string, any[]>} */
  const kept = new Map();
  const before = (/** @type {number} */ camX, /** @type {number} */ far) => {
    const key = `${Math.round(camX / 8)}:${far.toFixed(2)}`; let l = kept.get(key);
    if (!l) { const cx = (camX - X0 + W / 2) / ppm; l = all.filter((q) => { if (q.z0 >= far) return false; const z = Math.max(minZ, q.z0), z2 = Math.max(z, q.z1), h = W / 2 / f + 0.05; return q.x0 - cx < h * z2 + 0.3 && cx - q.x1 < h * z2 + 0.3; }); if (kept.size > 400) kept.clear(); kept.set(key, l); }
    return l;
  };
  /** the box of a mark in px of the whole picture (zoom 1) @param {any} m @param {any} c @param {number} t */
  const boxOf = (m, c, t) => { const par = m.par ?? 1, x = ((m.at ? m.at(t).x : m.x) - c.camX - W / 2) * par + W / 2, y = m.y - c.camY, w = m.w ?? 16, h = m.h ?? 16; return { x0: x - w / 2, x1: x + w / 2, y0: y - h * (m.up ?? 0.5), y1: y + h * (1 - (m.up ?? 0.5)) }; };
  /** @param {any} m a mark of the play world @param {{ camX: number, camY: number, zoom: number, focusX: number, focusY: number }} c @param {number} t */
  const look = (m, c, t) => {
    const cw = W / c.zoom, ch = H / c.zoom, l = clamp(c.focusX * W - cw / 2, 0, W - cw), u = clamp(c.focusY * H - ch / 2, 0, H - ch), b = boxOf(m, c, t), Z = lane + (m.depth ?? 0), far = Math.max(minZ * 1.1, Z - (m.person ? 0.05 : 0.3)), cx = (c.camX - X0 + W / 2) / ppm, eye = eye0 - c.camY / ppm, list = before(c.camX, far);
    const folk = (o.folk?.(t) ?? []).filter((q) => q.id !== m.id && (q.depth < (m.depth ?? 0) - 0.05 || (!m.person && Math.abs(q.depth - (m.depth ?? 0)) < 0.05))).map((q) => boxOf({ ...q, up: 1 }, c, t));
    let n = 0, inn = 0, free = 0;
    for (let j = 0; j < 7; j++) for (let i = 0; i < 6; i++) {
      const x = b.x0 + ((i + 0.5) / 6) * (b.x1 - b.x0), y = b.y0 + ((j + 0.5) / 7) * (b.y1 - b.y0); n++;
      if (x < l || x > l + cw || y < u || y > u + ch) continue; inn++;
      if (folk.some((q) => x > q.x0 + 3 && x < q.x1 - 3 && y > q.y0 && y < q.y1)) continue;
      if ((m.depth ?? 0) > 0.3 && painted(x + c.camX - X0, y + c.camY)) continue;
      if (!covered(list, cx, eye, x, y, far)) free++;
    }
    // (a thing larger than the picture fills it: that is seen as well)
    const fills = (Math.max(0, Math.min(b.x1, l + cw) - Math.max(b.x0, l)) * Math.max(0, Math.min(b.y1, u + ch) - Math.max(b.y0, u))) / (cw * ch), inside = Math.max(inn / n, Math.min(1, fills * 1.6));
    const close = before(c.camX, lane * 0.86).filter((q) => Math.abs(q.s.n[1]) < 0.5); let near = 0, middle = 0;
    for (let j = 0; j < 6; j++) for (let i = 0; i < 12; i++) if (close.length && covered(close, cx, eye, l + ((i + 0.5) / 12) * cw, u + ((j + 0.5) / 6) * ch, lane * 0.86)) { near++; if (i > 3 && i < 8) middle++; }
    // (somebody else cut through by the edge of the picture)
    const halves = (o.folk?.(t) ?? []).some((q) => { if (q.id === m.id || q.depth > 1.5) return false; const p = boxOf({ ...q, up: 1 }, c, t), part = (Math.min(p.x1, l + cw) - Math.max(p.x0, l)) / (p.x1 - p.x0), tall = Math.min(p.y1, u + ch) - Math.max(p.y0, u); return tall > 0 && part > 0.1 && (part < 0.92 || (p.y0 < u + 2 && p.y1 > u + ch * 0.3)); });
    return { halves, seen: inn ? (free / inn) * inside : 0, inside, px: (b.y1 - b.y0) * c.zoom, near: near / 72, middle: middle / 24 };
  };
  /** the cameras of a shot: its steps, or the beginning, the middle and the end of its move @param {any} s */
  const camsOf = (s) => {
    const at = (/** @type {number} */ k) => ({ camX: s.x0 + (s.move && s.type !== 'vertical' ? s.move.dir * Math.min(s.move.total, Math.round(s.move.total * k)) : 0), camY: s.y0 + (s.move && s.type === 'vertical' ? Math.round(s.move.dir * s.move.total * k) : 0), zoom: s.zoom, focusX: s.focusX, focusY: s.focusY }), T = (/** @type {number} */ k) => s.t0 + (s.t1 - s.t0) * k;
    if (s.ladder || s.crash) { const L = s.ladder ?? s.crash; return L.map((/** @type {any} */ q, /** @type {number} */ i) => ({ c: { ...at(0.5), ...q }, t: T((i + 0.5) / L.length), k: (i + 0.5) / L.length })); }
    if (s.type === 'whip' || s.type === 'reveal') return [{ c: at(1), t: T(0.9), k: 0.9 }];
    return [0.04, 0.5, 0.97].map((k) => ({ c: at(k), t: T(k), k }));
  };
  /** @param {any} s a shot @param {Record<string, any>} marks @returns {{ ok: boolean, q: number, lost: boolean, why: string, seen: number, near: number, px: number }} */
  const shot = (s, marks) => {
    const fine = { ok: true, q: 1, lost: false, why: '', seen: 1, near: 0, px: 0 };
    if (s.bay || s.black || s.type === 'follow' || !s.on || !marks[s.on] || marks[s.on].bay) return fine;
    const m = marks[s.on], other = s.row?.toward && s.zoom < 1.4 && marks[s.row.toward] && !marks[s.row.toward].bay && ['quiet', 'look', 'before', 'wrong'].includes(s.part) ? marks[s.row.toward] : null;
    // (who walks in is there at the end, who leaves at the beginning)
    const cams = camsOf(s).filter((q) => (s.coming ? q.k > 0.7 : s.going ? q.k < 0.3 : true)), L = (cams.length ? cams : camsOf(s)).map((q) => look(m, q.c, q.t)), part = ['hit', 'react', 'rise', 'dread', 'empty'].includes(s.part);
    const seen = L.reduce((a, q) => a + q.seen, 0) / L.length, mid = L[L.length >> 1], low = Math.min(...L.map((q) => q.seen)), near = L.reduce((a, q) => a + q.near, 0) / L.length, middle = L.reduce((a, q) => a + q.middle, 0) / L.length;
    const second = other ? look(other, camsOf(s)[0].c, s.t0).seen : 1, lost = mid.seen < SIGHT.lost || seen < SIGHT.lost || second < 0.2, bare = Boolean(m.bare && s.zoom > 1.3);
    const halves = !part && L[L.length >> 1].halves, ok = !lost && !halves && !bare && seen >= SIGHT.seen && low >= 0.25 && near <= SIGHT.near && middle <= SIGHT.middle && second >= 0.4;
    const q = Math.min(1, seen / 0.9) * 0.6 + Math.min(1, second) * 0.1 + (1 - Math.min(1, near * 1.3)) * 0.15 + (1 - Math.min(1, middle)) * 0.15 - (halves ? 0.08 : 0) - (lost ? 0.5 : 0) - (bare ? 0.4 : 0);
    const why = bare ? 'nothing stands there' : mid.inside < 0.4 ? 'it is out of the picture' : lost ? `only ${Math.round(Math.min(mid.seen, seen, second) * 100)} % of it can be seen` : near > SIGHT.near || middle > SIGHT.middle ? `things near the lens take ${Math.round(Math.max(near, middle) * 100)} %` : seen < SIGHT.seen ? `${Math.round(seen * 100)} % of it can be seen` : low < 0.25 ? 'it goes out of the picture' : second < 0.4 ? `"${s.row.toward}" is hidden` : halves ? 'somebody is cut through by the edge' : '';
    return { ok, q: part && !lost ? Math.max(q, 0.5) : q, lost: lost || bare, why, seen, near, px: mid.px };
  };

  // ---- what a place has: doors, windows, things
  const spot = (/** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ z, /** @type {number} */ w, /** @type {number} */ h) => { const k = f / z; return { x: X0 + x * ppm, y: hy + (eye0 - y) * k, w: w * k, h: h * k, depth: z - lane, par: lane / z }; };
  const beds = (o.holes ?? []).filter((q) => q.kind === 'bed').map((q) => ({ kind: 'bed', ...spot(q.x, q.y + q.h / 2, q.z, q.w, q.h) })).filter((q) => q.x > X0 - 900 && q.x < X1 + 900 && q.depth > -lane * 0.3 && q.depth < 14).filter((q, i, L) => !L.slice(0, i).some((v) => Math.abs(v.x - q.x) < 6 && Math.abs(v.depth - q.depth) < 0.6));
  const cells = (o.holes ?? []).filter((q) => q.kind === 'cell').map((q) => ({ kind: 'cell', ...spot(q.x, q.y + q.h / 2, q.z, q.w, q.h) })).filter((q) => q.w >= 16 && q.x > X0 + 20 && q.x < X1 - 20);      // (the doors of cells: bars, no hole in a wall)
  const ways = (o.holes ?? []).filter((q) => q.kind !== 'bed' && q.kind !== 'cell').map((q) => ({ kind: q.kind, ...spot(q.x, q.y + q.h / 2, q.z, q.w, q.h) })).filter((q) => q.h >= 20 && q.w >= 7 && q.x > X0 + 20 && q.x < X1 - 20 && q.depth > -lane * 0.4);
  /** can it be shown at all? From the middle, from the left, from the right @param {any} m */
  const openFrom = (m) => Math.max(...[0.5, 0.34, 0.66].map((k) => { const camX = clamp(Math.round(m.x - W / 2 - ((k - 0.5) * W) / (m.par ?? 1)), X0, X1 - W), sx = (m.x - camX - W / 2) * (m.par ?? 1) + W / 2; return look(m, { camX, camY: 0, zoom: 1.5, focusX: clamp(sx / W, 1 / 3, 2 / 3), focusY: clamp(m.y / H, 1 / 3, 2 / 3) }, 0).seen; }));
  /** the smallest thing of the place that a point lies on @param {any} m */
  const thingAt = (m) => {
    const Z = lane + (m.depth ?? 0), X = (m.x - X0) / ppm, Y = eye0 - ((m.y - hy) * Z) / f; let best = null;
    for (const { s, x0, x1, z0, z1 } of all) {
      if (x1 - x0 > 3.2 || s.V > 3 || X < x0 - 0.35 || X > x1 + 0.35 || Z < z0 - 1 || Z > z1 + 1 || s.n[1] !== 0) continue;
      const y0 = s.p0[1], y1 = y0 + s.V * Math.max(0.05, s.ev[1]); if (Y < y0 - 0.35 || Y > y1 + 0.35) continue;
      const size = Math.max(x1 - x0, 0.15) * (y1 - y0); if (size > 0.03 && (!best || size < best.size)) best = { size, ...spot((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, Math.max(x1 - x0, 0.15), y1 - y0) };
    }
    if (best) return best;
    if (surface && Math.abs(m.depth ?? 0) < 0.3) { let n = 0; for (let y = -10; y <= 10; y += 2) for (let x = -10; x <= 10; x += 2) if (painted(m.x - X0 + x, m.y + y)) n++; if (n > 24) return { x: m.x, y: m.y, w: 24, h: 24, depth: m.depth ?? 0, par: m.par ?? 1 }; }
    return null;
  };
  /**
   * Gives every mark its place and size, and adds the doors and windows of the place that can be shown.
   * @param {Record<string, any>} marks @param {(m: string) => void} [say] what was moved
   */
  const settle = (marks, say = () => {}) => {
    for (const [id, m] of Object.entries(marks)) {
      if (m.bay || m.w || m.x < X0 || m.x >= X1) continue;
      if (WAY.test(id)) {
        const kind = WINDOW.test(id) ? 'window' : 'door', w = ways.filter((q) => q.kind === kind && Math.abs(q.x - m.x) < 260).sort((a, b) => Math.abs(a.x - m.x) - Math.abs(b.x - m.x)).find((q) => openFrom(q) >= 0.6);
        if (w) { if (Math.abs(w.x - m.x) > 12 || Math.abs(w.depth - (m.depth ?? 0)) > 0.5) say(`mark "${id}" stands at the ${kind} of the place: x ${Math.round(w.x)} depth ${w.depth.toFixed(1)} (asked: ${Math.round(m.x)})`); Object.assign(m, { x: w.x, y: w.y, w: w.w, h: w.h, depth: w.depth, par: w.par, empty: true }); continue; }
      }
      const q = thingAt(m); if (q) { m.w = Math.max(14, q.w); m.h = Math.max(14, q.h); } else if (m.place0 !== undefined) { if (WAY.test(id)) delete marks[id]; else { m.bare = true; m.empty = false; m.w = 60; m.h = 60; } } else {       // (what a place names by itself and nothing stands at, a city far off: a wide picture of it, when the chapter asks)
        m.bare = true; m.w = 20; m.h = 20; say(`nothing stands at mark "${id}" (${Math.round(m.x)}, ${Math.round(m.y)}): give it an object, or the picture is of a bare wall`); }
    }
    const n = /** @type {Record<string, number>} */ ({}), has = (/** @type {any} */ q) => Object.values(marks).some((m) => !m.bay && !m.person && !m.bare && Math.abs(m.x - q.x) < 30 && m.empty);
    for (const q of [...ways].sort((a, b) => a.depth - b.depth || a.x - b.x)) {
      if (!['door', 'window'].includes(q.kind) || (n[q.kind] ?? 0) >= 3 || has(q) || openFrom(q) < 0.7) continue;
      let id = q.kind, i = 1; while (marks[id]) id = `${q.kind}${++i}`; n[q.kind] = (n[q.kind] ?? 0) + 1;
      marks[id] = { x: q.x, y: q.y, w: q.w, h: q.h, depth: q.depth, par: q.par, closeup: null, empty: true, found: true };
    }
    for (const [id, m] of Object.entries(marks)) m.id ??= id;
    return marks;
  };
  return { look, shot, settle, ways, beds, cells, openFrom };
}

/** Takes down what a place cuts into its walls while it is built: call before its paint. @param {any} space @returns {any[]} the list that fills */
export function recordHoles(space) {
  const out = /** @type {any[]} */ ([]), wall = space.wall, box = space.box, sprite = space.sprite, fence = space.fence, rails = /** @type {any[]} */ ([]);
  const along = (/** @type {number[]} */ a, /** @type {number[]} */ b, /** @type {number} */ y0, /** @type {any} */ q) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), ex = (b[0] - a[0]) / L, ez = (b[1] - a[1]) / L; out.push({ kind: q.kind, x: a[0] + ex * q.at, z: a[1] + ez * q.at, y: y0 + q.y0, w: q.w * Math.abs(ex), h: q.h }); };
  space.wall = (/** @type {any} */ q) => {
    for (const h of q.holes ?? []) { const kind = h.kind ?? 'gap'; along(q.from, q.to, q.y0 ?? 0, { kind: kind === 'gap' && (h.h ?? 2.15) > 1.9 && (h.y0 ?? 0) < 0.3 && (h.w ?? 1) < 2.6 ? 'door' : kind, at: h.at, y0: h.y0 ?? (kind === 'window' ? 1 : 0), w: h.w ?? 1, h: Math.min((q.y1 ?? 3) - (q.y0 ?? 0) - (h.y0 ?? 0), h.h ?? (kind === 'window' ? 1.2 : 2.15)) }); }
    for (const d of q.decals ?? []) if (d.kind === 'door' || d.kind === 'window') along(q.from, q.to, 0, { kind: d.kind, at: (d.u0 + d.u1) / 2, y0: d.v0, w: d.u1 - d.u0, h: d.v1 - d.v0 });
    return wall(q);
  };
  space.box = (/** @type {any} */ q) => {
    const c = Math.cos(q.yaw ?? 0), s = Math.sin(q.yaw ?? 0);
    // (a mattress, a pad: what somebody can lie on)
    { const [a, b] = Math.abs(c) > 0.7 ? [q.w, q.d] : [q.d, q.w]; if (q.h <= 0.2 && (q.y ?? 0) >= 0.3 && (q.y ?? 0) < 1 && Math.min(q.w, q.d) > 0.6 && Math.min(q.w, q.d) < 1.15 && Math.max(q.w, q.d) > 1.7 && Math.max(q.w, q.d) < 2.2) out.push({ kind: 'bed', x: q.x, z: q.z, y: 0, w: a, h: (q.y ?? 0) + q.h, d: b }); }
    for (const d of q.decals?.front ?? []) if (d.kind === 'door' || d.kind === 'window') { const u = (d.u0 + d.u1) / 2 - q.w / 2; out.push({ kind: d.kind, x: q.x + c * u + (s * q.d) / 2, z: q.z + s * u - (c * q.d) / 2, y: (q.y ?? 0) + d.v0, w: (d.u1 - d.u0) * Math.abs(c), h: d.v1 - d.v0 }); }
    return box(q);
  };
  // (the door of a cell: a picture of bars on the floor, or the gap between two lengths of bars as high as a room)
  space.sprite = (/** @type {any} */ q) => { if (q.w > 1.05 && q.w < 1.16 && q.h > 2 && q.h < 2.1 && (q.y ?? 0) < 0.1) out.push({ kind: 'cell', x: q.x, z: q.z, y: 0, w: q.w, h: q.h }); return sprite(q); };
  space.fence = (/** @type {any} */ q) => { if (q.kind === 'bars' && q.h > 2 && q.from[1] === q.to[1]) { for (const v of rails) if (v.from[1] === q.from[1]) for (const [a, b] of [[v.to[0], q.from[0]], [q.to[0], v.from[0]]]) if (b - a > 0.8 && b - a < 1.4) out.push({ kind: 'cell', x: (a + b) / 2, z: q.from[1], y: 0, w: b - a, h: 2.1 }); rails.push(q); } return fence(q); };
  return out;
}
