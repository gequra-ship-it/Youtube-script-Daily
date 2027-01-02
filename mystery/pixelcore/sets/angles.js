// @ts-check
// angles — from where the camera looks. Ten pictures of one room from the same side at the same height read as one; a film changes its stand:
//   low        the lens near the floor: the place towers, the ceiling comes into the picture        (a second space of the same place, with its horizon low)
//   high       from above the heads, outdoors: whoever walks there is small and alone               (the same with a high horizon)
//   door       from the next room, through the frame of a door: somebody is being watched
// (past the shoulder of who looks: switched off. The figures of the film are made to be small; as large as that they read as a chess pawn. A row that asks for it is shown level, with a note.)
// pickAngles marks the shots of a chapter (shot.angle); the rest is drawn by episode.js. A row may ask: angle: 'low' | 'high' | 'door' | 'level'.

export const ANGLES = Object.freeze(['low', 'high', 'door']);
/** height of the lens in metres */
export const EYES_AT = Object.freeze({ low: 0.62, high: 3.5 });
/** the row of the horizon for such a lens, as a share of the picture @param {'low' | 'high'} kind @param {{ ground: number, ppm: number, H: number }} o */
export const horizonOf = (kind, o) => (o.ground - EYES_AT[kind] * o.ppm) / o.H;
/** of the pictures that could, about so many take another stand than the usual one; never two of a kind in a row */
const SHARE = 0.55;

/**
 * @param {any[]} shots
 * @param {{ W: number, H: number, marks: Record<string, any>, seed: number, duration: number, outdoor: (place: number) => boolean, sightOf: (kind: string, place: number) => any,
 *   folk: (t: number, place: number) => { id: string, x: number, par: number, w: number, depth: number }[], warn: (m: string) => void, evalAt: (t: number) => any }} o
 */
export function pickAngles(shots, o) {
  const { W, H, marks } = o, had = /** @type {Record<string, number>} */ ({ low: 0, high: 0, door: 0 }); let could = 0, taken = 0, last = '';
  shots.forEach((s, i) => {
    const asked = s.row?.angle; if (asked === 'shoulder') { o.warn(`shot p${s.p}: the angle "shoulder" is switched off: shown level`); last = ''; return; } if (asked === 'level') { last = ''; return; }
    if (asked !== undefined && !ANGLES.includes(asked)) throw new Error(`shot p${s.p}: no angle "${asked}" (have: ${ANGLES.join(' ')} level)`);
    if (s.bay || s.black || s.closeup || s.row?.says !== undefined || (s.beat && !['release', 'relief'].includes(s.part)) || s.ladder || s.crash || !['hold', 'hand', 'drift', 'truck'].includes(s.type) || s.coming || s.going || !marks[s.on]) { last = ''; if (asked) o.warn(`shot p${s.p}: no angle "${asked}" in a ${s.beat ?? s.type}`); return; }
    const mid = (s.t0 + s.t1) / 2, ok = /** @type {string[]} */ ([]), m = marks[s.on], cw = W / s.zoom, cams = [s.t0 + 0.05, mid, s.t1 - 0.05].map(o.evalAt);
    /** where something stands in the picture at the beginning, the middle and the end: 0 left edge, 1 right edge */
    const at = (/** @type {any} */ q) => cams.map((c, k) => ((((q.at ? q.at([s.t0, mid, s.t1][k]).x : q.x) - c.camX - W / 2) * (q.par ?? 1) + W / 2) - (c.focusX * W - cw / 2)) / cw), on = at(m), folk = o.folk(mid, s.place).filter((q) => q.depth < 3).map((q) => ({ id: q.id, x: at({ x: q.x, par: q.par }), w: q.w / cw / 2 }));
    for (const kind of /** @type {const} */ (['low', 'high'])) if (Math.abs(m.depth ?? 0) < 0.06 && s.zoom <= 1.5 && (kind === 'low' || o.outdoor(s.place))) { const see = o.sightOf(kind, s.place); if (see && see.shot(s, marks).ok) ok.push(kind); }
    // (nobody stands in the frame of the door, and what is shown lies in the opening)
    if (!o.outdoor(s.place) && s.zoom <= 1.5 && s.type !== 'truck' && on.every((v) => v > 0.27 && v < 0.73) && folk.every((q) => q.x.every((v) => v + q.w < 0 || v - q.w > 1 || (v - q.w > 0.17 && v + q.w < 0.83)))) ok.push('door');
    if (asked) { if (ok.includes(asked)) { s.angle = asked; had[asked]++; last = asked; } else { o.warn(`shot p${s.p} on "${s.on}": angle "${asked}" does not show it: shown level`); last = ''; } return; }
    if (!ok.length) { last = ''; return; }
    could++;
    const next = ok.filter((k) => k !== last).sort((a, b) => had[a] - had[b] || ((o.seed + i) % 2 ? ok.indexOf(a) - ok.indexOf(b) : ok.indexOf(b) - ok.indexOf(a)))[0];
    if (!next || taken >= could * SHARE + 0.5) { last = ''; return; }
    s.angle = next; had[next]++; taken++; last = next;
  });
  return had;
}

/** dark wood in four tones, its worn edge the only thing that catches light */
const WOOD = [0x070a10, 0x0c111a, 0x151d2a, 0x31415a];
/** The frame of a door, seen from the dark of the next room. @param {any} r @param {number} x0 the corner of the picture in world px @param {number} y0 @param {number} w @param {number} h @param {number} side where the light comes from */
export function drawDoor(r, x0, y0, w, h, side) {
  const b = r.batch.style({ z: 0.05, occ: 0, emis: 26 }), a = Math.round(w * 0.135), c = Math.round(w * 0.105), L = side > 0 ? a : c, R = side > 0 ? c : a, top = Math.round(h * 0.085);
  for (const [x, n, d] of [[0, L, 1], [w - R, R, -1]]) {
    const e = d > 0 ? x + n : x, bar = (/** @type {number} */ u, /** @type {number} */ k, /** @type {number} */ t) => b.rect(x0 + (d > 0 ? e - u - k : e + u), y0, k, h, WOOD[t]);
    bar(0, n, 0); bar(1, Math.max(3, Math.round(n * 0.2)), 1); bar(Math.round(n * 0.2) + 3, 1, 2); bar(Math.round(n * 0.2) + 5, Math.round(n * 0.3), 1); bar(0, 1, 3);
  }
  b.rect(x0 + L, y0, w - L - R, top, WOOD[0]); b.rect(x0 + L, y0 + top - 3, w - L - R, 2, WOOD[1]); b.rect(x0 + L, y0 + top - 1, w - L - R, 1, WOOD[2]);
}
