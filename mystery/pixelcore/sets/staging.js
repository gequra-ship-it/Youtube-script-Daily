// @ts-check
// Staging: what people do between the moments the script names. Nobody stands through a chapter in one pose.
//
//   people: [{ id: 'hero', x: 420, enter: 'left', exit: 'right', path: [{ p: 3, act: 'reach', to: 'drawer' }, { p: 4, f: 0.5, act: 'crouch' }] }]
//
//   act, to, dur   a step of the path that is an act of ACTIONS: to a mark (an object, a door, a person), for dur seconds. Acts that need to be near walk there first
//   enter, exit    'left' | 'right': from which side of the picture they come in, to which they go · false: they are there, they stay.
//                  The first of the people comes in and goes by itself, when the chapter leaves it the time
//   stage          false: nothing is added, only what the chapter says · true: also for the second person (walks as well) · 'pace': walks up and down.
//                  Else nobody walks without something to walk to, not twice in 14 s, and not at all while something frightening is told
//
// What is added follows the paragraphs: a few seconds of every one, an act that was not seen lately, to something that stands near. It keeps off the beats,
// the signs, the follows and every step the chapter itself gives; whoever went somewhere is back in his place before a beat.

/**
 * What one can do. near: px he stands beside it (walks there first) · dur: s · set: what the body is told, `to` in it is the mark · clip: the name of the
 * needs: cannot be done without a door, a wall (anything as high as half of him will do), a table or a person: he goes to it and stands as at says: 'mid' before its
 * middle, 'latch' where the hand finds it, 'leaf' with the palms on it, 'edge' gap px from its side, 'back' with his back gap px from it, 'body' gap px from the person (px for a body of 62)
 * back: px (62) of free floor it takes behind him, for so many pushes: he makes that way himself and is taken there when it is over. BACK goes away from the thing it names, the face to it
 * movement in sets/motion.js, for whoever draws the body (state.act, state.actT) · touch: px to it when the words say so · stay: he stays at it until something else happens · own: needs nothing to do it with · way: only for doors and windows · low: px over the floor at most
 */
export const ACTIONS = /** @type {Record<string, { clip: string, dur: number[], near?: number, own?: boolean, way?: boolean, touch?: number, stay?: boolean, thing?: boolean, low?: number, away?: boolean, said?: boolean, needs?: 'door' | 'wall' | 'table' | 'person', at?: string, gap?: number, mate?: string, walks?: number, back?: (push: number) => number, set: any }>} */ (Object.freeze({
  lookRound: { clip: 'lookRound', dur: [3.2, 4.4], own: true, set: { gesture: 'lookRound' } },
  look:      { clip: 'look_at', dur: [2.6, 4], set: { gesture: 'shade', lookAt: 'to', dir: 'to' } },
  point:     { clip: 'point', dur: [2, 2.8], said: true, set: { gesture: { name: 'point', aim: 'to' }, lookAt: 'to', dir: 'to' } },
  study:     { clip: 'think', dur: [3.4, 5], near: 24, thing: true, set: { gesture: 'think', lookAt: 'to', dir: 'to' } },
  reach:     { clip: 'reach', dur: [2.4, 3.2], near: 17, thing: true, set: { gesture: { name: 'reach', aim: 'to' }, lookAt: 'to', dir: 'to' } },
  crouch:    { clip: 'crouch', dur: [3.4, 4.8], near: 19, thing: true, low: 44, set: { pose: 'crouch', lookAt: 'to', dir: 'to' } },
  kneel:     { clip: 'kneelWork', dur: [3.4, 4.8], near: 19, said: true, stay: true, set: { pose: 'kneel', lookAt: 'to', dir: 'to' } },
  peer:      { clip: 'peek', dur: [3, 4], near: 30, way: true, set: { gesture: 'peek', lookAt: 'to', dir: 'to' } },
  listen:    { clip: 'listen', dur: [3, 4.2], near: 34, touch: 9, way: true, set: { clip: 'listen', lookAt: 'to', dir: 'to' } },
  knock:     { clip: 'knock', dur: [2, 3], said: true, near: 30, touch: 12, set: { gesture: 'knock', lookAt: 'to', dir: 'to' } },
  sitFloor:  { clip: 'sitFloor', dur: [5, 9], said: true, near: 52, touch: 52, stay: true, set: { clip: 'sitFloor', dir: 'away' } },
  earDoor:   { clip: 'earDoor', dur: [4, 7], said: true, stay: true, needs: 'door', at: 'edge', gap: 8, set: { gesture: 'earWall' } },
  earWall:   { clip: 'earWall', dur: [4, 7], said: true, stay: true, needs: 'wall', at: 'edge', gap: 12, set: { gesture: 'earWall' } },
  latch:     { clip: 'latch', dur: [3, 5], said: true, stay: true, needs: 'door', at: 'latch', gap: 14, set: { gesture: { name: 'latch', aim: 'to' } } },
  holdDoor:  { clip: 'holdDoor', dur: [4, 8], said: true, stay: true, needs: 'door', at: 'leaf', gap: 18, set: { gesture: 'holdDoor' } },
  backDoor:  { clip: 'backDoor', dur: [4, 8], said: true, stay: true, needs: 'door', at: 'back', gap: 16, set: { gesture: 'backDoor' } },
  sitWall:   { clip: 'sitWall', dur: [6, 12], said: true, stay: true, needs: 'wall', at: 'back', gap: 13, set: { gesture: 'sitWall' } },
  sitHug:    { clip: 'sitHug', dur: [6, 12], said: true, stay: true, needs: 'wall', at: 'back', gap: 13, set: { gesture: 'sitHug' } },
  lookUnder: { clip: 'lookUnder', dur: [4, 6], said: true, needs: 'table', at: 'edge', gap: 24, set: { gesture: 'lookUnder' } },
  tend:      { clip: 'tend', dur: [5, 9], said: true, stay: true, needs: 'person', at: 'body', gap: 12, set: { gesture: 'tend' } },
  pullBack:  { clip: 'pullBack', dur: [1.4, 2.4], said: true, needs: 'person', at: 'body', gap: 24, mate: 'pulled', set: { gesture: 'pullBack' } },
  carryEnd:  { clip: 'carryEnd', dur: [4, 8], said: true, needs: 'person', at: 'body', gap: 74, mate: 'carryLead', walks: 24, set: { gesture: 'carryEnd', hold: 'stretcher' } },
  drag:      { clip: 'drag', dur: [4, 8], said: true, needs: 'person', at: 'body', gap: 46, mate: 'dragged', walks: -12, set: { gesture: 'drag' } },
  backAway:  { clip: 'backAway', dur: [2, 4], said: true, back: () => 24, set: { gesture: 'backAway' } },
  fallBack:  { clip: 'fallBack', dur: [4, 7], said: true, stay: true, back: (push) => 62 * (0.14 + 0.17 * push), set: { gesture: 'fallBack' } },
  pushAway:  { clip: 'pushAway', dur: [3, 6], said: true, stay: true, back: (push) => 62 * 0.17 * push, set: { gesture: 'pushAway' } },
  pulled:    { clip: 'pulled', dur: [1.4, 2.4], said: true, set: { gesture: 'pulled' } },
  carryLead: { clip: 'carryLead', dur: [4, 8], said: true, set: { gesture: 'carryLead' } },
  dragged:   { clip: 'dragged', dur: [4, 8], said: true, set: {} },
  table:     { clip: 'table', dur: [5, 9], said: true, stay: true, set: { pose: 'table' } },
  turnAway:  { clip: 'turnAway', dur: [2.8, 3.8], own: true, away: true, set: { gesture: 'sigh', dir: 'away' } },
  wait:      { clip: 'stand_hips', dur: [3, 4.4], own: true, set: { gesture: 'hips' } },
  hug:       { clip: 'hug', dur: [3, 4], own: true, set: { gesture: 'hug' } },
  think:     { clip: 'think', dur: [3, 4.2], own: true, set: { gesture: 'think' } },
  wipe:      { clip: 'wipe_brow', dur: [2, 2.8], own: true, set: { gesture: 'wipe' } },
  phone:     { clip: 'phone', dur: [4, 6], said: true, set: { pose: 'phone' } },
  write:     { clip: 'write', dur: [4, 6], said: true, near: 14, set: { pose: 'write', dir: 'to' } },
  work:      { clip: 'work', dur: [4, 6], said: true, near: 16, set: { pose: 'work', dir: 'to', lookAt: 'to' } },
  read:      { clip: 'read', dur: [3.4, 5], said: true, set: { gesture: 'read' } },
  give:      { clip: 'give', dur: [2, 2.8], said: true, near: 30, set: { gesture: { name: 'give', aim: 'to' }, dir: 'to', lookAt: 'to' } },
  talk:      { clip: 'talk', dur: [3, 5], said: true, set: { gesture: 'talk', dir: 'to', lookAt: 'to' } },
}));
/** what the thing may be that an act needs */
/** where the hand finds the latch of a door, in px from the middle of its mark @param {any} m */
export const latchOf = (m) => [(m.turn ?? 1) * (m.real?.[0] ?? m.w ?? 40) * 0.32, (m.real?.[1] ?? m.h ?? 80) * 0.08];
const WAYS = /^(door|gate|hatch)|door$|_door|gate$/i, TABLES = /table|desk|bed|bench|counter|sofa|couch|cot|cart|gurney|shelf|cabinet|car$|van$|truck/i;
/** does this mark serve? @param {string} need @param {string} id @param {any} m @param {number} size @param {number} [depth] his own, m */
export function serves(need, id, m, size, depth = 0) {
  const far = (m?.depth ?? 0) - depth; if (!m || m.bay || far > 1.75 || far < -0.6) return false;
  if (need === 'person') return Boolean(m.person && !m.narrates); if (m.person || m.bare) return false;
  const way = WAYS.test(id) || WAYS.test(m.kind ?? ''); if (need === 'door') return way;
  if (need === 'table') return TABLES.test(id) || TABLES.test(m.kind ?? '');
  return !/window|lamp|light|clock|sign|bell/i.test(id) && (m.h ?? 0) >= size * 0.42 && (m.w ?? 0) >= 8;
}
/** px a second: a calm walk, and one that is careful */
export const PACE = Object.freeze({ walk: 48, slow: 24 });
/** px from the place somebody takes to the edge of the picture he comes in by: a third of it and his own width */
const DOORSTEP = 184;
/** poses out of which an act may be added */
export const FREE = new Set(['stand', 'walk', undefined]);

/**
 * @param {{ id: string, rec: any, track: any, par?: number, home: (t: number) => { x: number, walking: boolean }, main: boolean, size: number }} who home: where the chapter itself has him
 * @param {{ marks: Record<string, any>, clock: any, duration: number, playW: number, bounds?: (x: number) => number[], seed: number, busy: number[][], ground: number, tense: (t: number) => boolean, warn: (m: string) => void, fault?: (m: string) => void }} o busy: [from, to] where nothing is added
 * @returns {{ acts: any[], moments: { who: string, t0: number, t1: number, kind: string, to: string | null }[] }}
 */
export function stagePerson(who, o) {
  const { id, rec, track, home, size } = who, { marks, clock, duration: D, playW, seed } = o, acts = /** @type {any[]} */ ([]), moments = /** @type {any[]} */ ([]), busy = [...o.busy];
  const hash = (/** @type {number} */ i) => { let h = Math.imul(i + 1, 0x9E3779B1) ^ Math.imul(seed + 7, 0x85EBCA6B); h = Math.imul(h ^ (h >>> 15), 0xC2B2AE35); return ((h ^ (h >>> 13)) >>> 0) / 4294967296; };
  const xOf = (/** @type {string} */ to, /** @type {number} */ t) => { const m = marks[to]; return m.at ? m.at(t).x : m.x; }, edges = (/** @type {number} */ x) => o.bounds?.(x) ?? [0, playW];
  /** not out of the place he is in */
  const keep = (/** @type {number} */ x, /** @type {number} */ now) => { const [a, b] = edges(now); return Math.max(a + 24, Math.min(b - 24, Math.round(x))); };
  /** does it: [when it is over] @param {string} name @param {string | null} to @param {number} t @param {number} dur */
  const act = (name, to, t, dur, /** @type {any} */ more = {}) => {
    const A = ACTIONS[name], x = track.at(t).x, side = to ? Math.sign(xOf(to, t) - x) || 1 : track.at(t).dir, set = JSON.parse(JSON.stringify(A.set));
    for (const q of [set, set.gesture]) if (q && typeof q === 'object') for (const k of Object.keys(q)) if (q[k] === 'to') { if (k === 'dir') q[k] = side; else if (to) q[k] = to; else delete q[k]; } else if (q[k] === 'away') q[k] = -side;
    if (typeof set.clip === 'string') set.clip = { name: set.clip, t0: t };
    acts.push({ who: id, t0: t, t1: Math.min(D, t + dur), set: { ...set, act: A.clip, ...more.set }, staged: true, ...(more.at ? { at: more.at } : {}), ...(more.said ? { said: more.said } : {}) }); moments.push({ who: id, t0: t, t1: Math.min(D, t + dur), kind: name, to });
  };
  /** goes there: the second he arrives @param {number} t @param {number} x @param {number} pace */
  const go = (t, x, pace) => { const now = track.at(t).x, to = keep(x, now), d = Math.abs(to - now); if (d < 5) return t; track.go(t, to, pace); return t + d / pace; };
  /** nobody stands in somebody else */
  const taken = (/** @type {number} */ x, /** @type {number} */ t, /** @type {string} */ to) => Object.entries(marks).some(([k, m]) => k !== id && k !== to && m.person && !m.depth && (!m.window || (t >= m.window[0] && t < m.window[1])) && Math.abs(xOf(k, t) - x) < 22);
  const beside = (/** @type {string} */ to, /** @type {number} */ t, /** @type {number} */ near, before = false) => { const x = xOf(to, t), from = track.at(t).x, gap = before ? near : near + Math.min(40, (marks[to].w ?? 0) / 2), a = x - gap, b = x + gap; if (taken(a, t, to) !== taken(b, t, to)) return taken(a, t, to) ? b : a; return Math.abs(a - from) <= Math.abs(b - from) ? (a < edges(x)[0] + 24 ? b : a) : b > edges(x)[1] - 24 ? a : b; };

  // ---- acts that need something: to it, and the right way round. Nothing of the kind in reach: said as a fault, film_check stops there
  const par = who.par ?? 1, fault = (/** @type {string} */ m) => (o.fault ?? o.warn)(m);
  /** where to stand for it: the thing, his own px and side @param {string} name @param {string | null} to @param {number} t @param {string} what */
  const standFor = (name, to, t, what) => {
    const A = ACTIONS[name], need = /** @type {string} */ (A.needs), x = track.at(t).x / par, [lo, hi] = edges(x), s = (size / 62);
    if (to && !serves(need, to, marks[to], size, rec.depth ?? 0)) { fault(`${what}: ${name} needs a ${need}, and "${to}" is none that ${id} can reach (${marks[to]?.depth - (rec.depth ?? 0) > 1.75 ? `${marks[to].depth.toFixed(1)} m behind the lane` : marks[to]?.h < size * 0.42 ? 'too low' : 'another kind of thing'})`); return null; }
    to ??= Object.entries(marks).filter(([k, m]) => k !== id && serves(need, k, m, size, rec.depth ?? 0) && m.x >= lo && m.x < hi && (!m.window || (t >= m.window[0] && t < m.window[1]))).map(([k]) => ({ k, d: Math.abs(xOf(k, t) - x) })).filter((q) => q.d < 320).sort((a, b) => a.d - b.d)[0]?.k ?? null;
    if (!to) { fault(`${what}: ${name} needs a ${need}, and ${id} at x ${Math.round(x)} has none within reach: put one there, or name it (on / to)`); return null; }
    const m = marks[to], mx = xOf(to, t), half = (m.real?.[0] ?? m.w ?? 24) / 2, gap = /** @type {number} */ (A.gap) * s, way = WAYS.test(to) || WAYS.test(m.kind ?? ''), from = Math.sign(x - mx) || -track.at(t).dir || 1;
    /** he stands on this side of it, and looks that way: [px from its middle, dir] @param {number} d */
    const on = (d) => (A.at === 'mid' ? [-(track.at(t).dir || 1) * 9 * s, track.at(t).dir || 1] : A.at === 'latch' ? [(m.turn ?? 1) * half * 0.58 + d * gap, -d] : A.at === 'leaf' ? [d * gap, -d] : A.at === 'body' ? [d * gap, -d] : A.at === 'back' ? (way ? [d * (gap - half * 0.75), d] : [d * (half + gap), d]) : [d * (half + gap), -d]);
    const sides = [from, -from], fits = (/** @type {number} */ d) => { const v = mx + on(d)[0]; return v > lo + 20 && v < hi - 20 && !taken(v, t, to ?? ''); }, d = sides.find(fits) ?? sides[0], [dx, dir] = on(d);
    return { to, x: (mx + dx) * par, dx, dir };
  };
  /** the act, its thing and its side, for acts.push @param {any} q @param {string} [said] */
  const doing = (q, said) => ({ at: { to: q.to, dx: q.dx, dir: q.dir }, said, set: { dir: q.dir } });

  /** how fast a track really goes: whole frames a px */
  const real = (/** @type {number} */ v) => { const q = Math.abs(v); return q >= 24 ? 24 * Math.round(q / 24) : 24 / Math.max(1, Math.round(24 / q)); };
  /** the picture of it holds the whole way @param {any} q @param {number} x @param {number} far */
  const went = (q, x, far) => { const w = (q.act === 'dragged' ? 34 : 12) * (size / 62); q.spans[id] = [Math.min(x, x + far) / par - w, Math.max(x, x + far) / par + w]; };
  /**
   * Away from something, backwards: on his feet, or falling and on the floor. He faces it, or else has the longer way behind him. Too near to what is behind him: he stands further ahead,
   * falls shorter, or turns; no room at all is a fault. Returns where he stands, how long it lasts and what comes after
   * @param {string} name @param {string | null} to @param {number} t0 @param {number} until @param {{ push?: number, put: (x: number) => void, sits?: boolean, more?: boolean, what: string, said?: boolean, with?: string[] }} q
   */
  const backs = (name, to, t0, until, q) => {
    const A = ACTIONS[name], s = size / 62, feet = name === 'backAway', T = until - t0, x = track.at(t0).x / par, [lo, hi] = edges(x), mx = to ? xOf(to, t0) : 0;
    const solid = Object.entries(marks).filter(([k, m]) => k !== id && !m.bay && !m.bare && !(q.with ?? []).includes(k) && Math.abs((m.depth ?? 0) - (rec.depth ?? 0)) < 0.25 && (m.person ? !m.narrates : (m.h ?? 0) >= size * 0.25 && !WAYS.test(k)) && (!m.window || (t0 >= m.window[0] && t0 < m.window[1])));
    /** free px behind (or ahead of) who stands at x @param {number} x @param {number} d */
    const free = (x, d) => Math.min(d > 0 ? hi - 14 - x : x - lo - 14, ...solid.map(([k, m]) => (xOf(k, t0) - x) * d - (m.w ?? 24) / 2 - 4 * s).filter((v, i) => (xOf(solid[i][0], t0) - x) * d > (solid[i][1].w ?? 24) / 2));
    // (what the hands and the seat take behind him when he sits)
    const body = feet ? 10 * s : 20 * s, most = q.push ?? Math.max(1, Math.min(5, Math.floor((T - (name === 'fallBack' ? 1.8 : 0)) / 0.75))), v = feet ? (T < 2.6 ? 24 : 12) * par : 0, need = (/** @type {number} */ n) => (feet ? Math.min(60 * s, Math.max(20 * s, (v / par) * T)) : /** @type {any} */ (A.back)(n) * s) + body;
    const ahead = to ? Math.sign(mx - x) || track.at(t0).dir || 1 : 0, was = track.at(t0).dir || 1, dir = ahead || (free(x, -was) >= need(most) || free(x, -was) >= free(x, was) ? was : -was);
    let at = x, n = most; const short = need(n) - free(x, -dir);
    if (short > 0 && !q.sits) { const step = Math.max(0, Math.min(short, 90 * s, to ? Math.abs(mx - x) - (marks[to].w ?? 24) / 2 - 16 * s : 90 * s, free(x, dir))); at = x + dir * Math.round(step); }
    const room = free(at, -dir); if (!feet) while (n > 0 && need(n) > room) n--;
    if (feet ? room - body < 12 * s : n < 1 || need(n) > room) fault(`${q.what}: ${name} needs ${Math.round(need(feet ? 0 : 1))} px free behind ${id}, and there are ${Math.round(room)} at x ${Math.round(at)}: put him further ${dir > 0 ? 'right' : 'left'}, or name what he backs away from (on)`);
    if (Math.abs(at - x) > 2) q.put(at * par);
    const way = feet ? Math.max(0, Math.min(room - body, 60 * s, (real(v) / par) * T)) : /** @type {any} */ (A.back)(n) * s, end = (at - dir * way) * par;
    act(name, null, t0, T, { ...(q.said ? { said: name } : {}), set: { dir, ...(feet ? {} : { gesture: { name: name === 'pushAway' && !q.sits ? 'fallBack' : name, push: n } }) } });
    /** @type {[number, number]} */ const span = [Math.min(at, at - dir * way) - (dir > 0 ? body : 0), Math.max(at, at - dir * way) + (dir > 0 ? 0 : body)];
    if (feet) { track.go(t0, end, v, true); return { span, after: until }; }
    // (his body has made the way, the track makes it up in one step at the same moment; then he gets up, if nothing else waits)
    if (until >= D - 0.05) return { span, after: until }; track.go(until, end, 0, true); if (q.more) return { span, after: until };
    const up = Math.min(D, until + 26 / 12); acts.push({ who: id, t0: until, t1: up, set: { clip: { name: 'crouchUp', t0: until }, act: 'crouchUp', dir }, staged: true }); return { span, after: up };
  };

  // ---- what is being said of him (says.js): he is at it before the words begin. He walks there if there is time; if not, the cut to that picture finds him there
  const said = rec.says ?? []; let was = 0, begins = 0;
  said.forEach((/** @type {any} */ q, /** @type {number} */ i) => {
    const A = q.act ? Object.hasOwn(ACTIONS, q.act) ? ACTIONS[q.act] : null : undefined, t0 = Math.max(0, q.t0 - 0.35), next = Math.min(said[i + 1]?.t0 - 0.35 || D, ...o.busy.filter((b) => b[1] > q.t1).map((b) => Math.max(b[0], q.t1)));
    if (A === null) throw new Error(`says p${q.p} "${q.words}": no act "${q.act}" (have: ${Object.keys(ACTIONS).join(' ')})`);
    if (A && (A.needs || q.mate)) {
      const until = A.stay ? Math.max(q.t1 + 0.4, Math.min(next, clock.at(Math.floor(q.p) + 1))) : Math.min(Math.max(next, q.t1), q.t1 + 1.2), B = q.mate ? ACTIONS[q.mate] : A, v = (B.walks ?? 0) * (size / 62), name = `says p${q.p} "${q.words ?? ''}"`;
      // (he has arrived, and the hand lies where it belongs, before the first word of it: 0.9 s, where there is time)
      let s0 = t0; const put = (/** @type {number} */ x) => { const d = Math.abs(x - track.at(t0).x); for (const at of v ? [t0] : [Math.max(0, q.t0 - 0.9), t0]) { const a = at - d / PACE.walk - 0.1; if (a > was && !busy.some((b) => b[0] < at && b[1] > a)) { if (d > 3) track.go(a, x, PACE.walk); s0 = at; return d > 3 ? a : at; } } if (d > 3) track.go(Math.max(0, t0 - 0.02), x, 0); return t0; };
      // (two who walk together: the one in front stands where he is when it begins, and both know which way there is room)
      if (q.mate) { const x = track.at(t0).x, dir = q.way(x / par, edges(x / par)); if (v) { const far = Math.sign(v) * dir * Math.min(real(v) * (until - t0), 130); track.go(t0, x + far, Math.abs(v), v < 0); went(q, x, far); } act(q.act, null, t0, until - t0, { said: q.act, set: { ...q.set, ...(q.act === 'dragged' ? {} : { dir: q.act === 'pulled' ? dir : dir }) } }); busy.push([t0 - 0.6, until + 0.4]); was = until; return; }
      const to = q.on ?? q.thing ?? null, at = standFor(q.act, to, t0, name); if (!at) { was = until; return; }
      if (q.act === 'tend' && !['lie', 'sleep'].includes(marks[at.to].pose)) fault(`${name}: tend: ${at.to} does not lie (pose: 'lie', bed: false)`);
      if (q.act === 'drag' && marks[at.to].pose !== 'lie') fault(`${name}: drag: ${at.to} does not lie (pose: 'lie', bed: false)`);
      if (q.way) { const mx = xOf(at.to, t0), dir = q.way(mx, edges(mx)); at.dx = -dir * /** @type {number} */ (A.gap) * (size / 62); at.dir = dir; at.x = (mx + at.dx) * par; }
      const began = put(at.x); if (v) { const far = Math.sign(v) * at.dir * Math.min(real(v) * (until - t0), 130); track.go(t0, at.x + far, Math.abs(v), v < 0); went(q, at.x, far); }
      act(q.act, at.to, s0, until - s0, { ...doing(at, q.act), set: { dir: at.dir, ...q.set } }); busy.push([Math.min(began, t0) - 0.6, until + 0.4]); was = until; return;
    }
    if (A?.back) {
      const on = q.on ?? q.thing ?? null, to = on && marks[on] && !marks[on].bay ? on : null, until = A.stay ? said[i + 1]?.act === 'pushAway' ? next : Math.max(q.t1 + 0.4, Math.min(next, clock.at(Math.floor(q.p) + 1))) : Math.min(Math.max(next, q.t1), q.t1 + 1.2), sits = q.act === 'pushAway' && /^(fallBack|pushAway|sit|lie)/.test(said[i - 1]?.act ?? rec.pose ?? '');
      let began = t0; const put = (/** @type {number} */ x) => { const a = t0 - Math.abs(x - track.at(t0).x) / PACE.walk - 0.1, clear = a > was && !busy.some((b) => b[0] < t0 && b[1] > a); track.go(clear ? a : Math.max(0, t0 - 0.02), x, clear ? PACE.walk : 0); if (clear) began = a; };
      const v = backs(q.act, to, t0, until, { put, sits, more: said[i + 1]?.act === 'pushAway', what: `says p${q.p} "${q.words ?? ''}"`, said: true, with: q.whos }); q.spans[id] = v.span; busy.push([Math.min(began, t0) - 0.6, v.after + 0.4]); was = v.after; return;
    }
    const to = q.on ?? q.thing ?? null; if (A && !A.own && !A.near && ['point', 'look'].includes(q.act) && !to) throw new Error(`says p${q.p} "${q.words}": ${q.act} needs on, a mark`);
    if (to && marks[to] && !marks[to].bay && A?.near && !rec.depth) { const x = beside(to, t0, A.touch ?? A.near, A.touch !== undefined && (marks[to].depth ?? 0) >= 0.4), d = Math.abs(x - track.at(t0).x), walk = d / PACE.walk; if (d > 4) { const from = t0 - walk - 0.1; const clear = from > was && !busy.some((b) => b[0] < t0 && b[1] > from); track.go(clear ? from : Math.max(0, t0 + 0.05), keep(x, track.at(t0).x), clear ? PACE.walk : 0); if (clear) begins = from; } }
    const until = A?.stay ? Math.max(q.t1 + 0.4, Math.min(next, clock.at(Math.floor(q.p) + 1))) : Math.min(Math.max(next, q.t1), q.t1 + 1.2);
    if (A) act(q.act, to, t0, until - t0, { said: q.act }); busy.push([Math.min(begins || t0, t0) - 0.6, until + 0.4]); was = until; begins = 0;
  });

  // ---- a gesture of the chapter that needs something: 'holdDoor' is done at a door, wherever the chapter put him
  { const steps = [...(rec.gesture || rec.pose ? [{ p: null, t: 0, gesture: rec.gesture, to: rec.to }] : []), ...(rec.path ?? []).map((/** @type {any} */ s) => ({ ...s, t: clock.at(s.p, s.f ?? 0) }))].sort((a, b) => a.t - b.t);
    steps.forEach((s, i) => {
      const name = typeof s.gesture === 'string' ? s.gesture : s.gesture?.name; if (!name || !Object.hasOwn(ACTIONS, name) || !(ACTIONS[name].needs || ACTIONS[name].back) || s.act !== undefined) return;
      const t = Math.max(0, s.t), until = steps.slice(i + 1).find((v) => v.gesture !== undefined || v.pose !== undefined || v.x !== undefined || v.act !== undefined)?.t ?? D;
      if (ACTIONS[name].back) { if (s.x === undefined) { const v = backs(name, s.to ?? null, t, name === 'backAway' ? Math.min(until, t + 4) : until, { push: s.gesture.push, put: (x) => track.go(t === 0 ? -0.5 : Math.max(0, t - 0.02), x, 0), sits: name === 'pushAway', what: `${id}${s.p === null ? '' : ` p${s.p}`}` }); busy.push([t - 0.6, v.after + 0.4]); } return; }
      const at = standFor(name, s.to ?? null, t, `${id}${s.p === null ? '' : ` p${s.p}`}`); if (!at) return;
      const far = Math.abs(at.x - track.at(t).x); if (marks[at.to].person && marks[at.to].goes) return; if (far > 3) { const a = t - far / PACE.walk, walks = s.p !== null && a > 0 && !busy.some((b) => b[0] < t && b[1] > a); track.go(walks ? a : t === 0 ? -0.5 : t - 0.02, at.x, walks ? PACE.walk : 0); }
      act(name, at.to, t, until - t, { ...doing(at), set: { dir: at.dir, ...(s.hold !== undefined ? { hold: s.hold } : rec.hold !== undefined ? { hold: rec.hold } : {}) } }); busy.push([t - 0.6, until + 0.4]);
    }); }

  // ---- what the chapter asks for itself
  for (const q of [...(rec.path ?? [])].filter((s) => s.act !== undefined).map((s) => ({ ...s, t: clock.at(s.p, s.f ?? 0) })).sort((a, b) => a.t - b.t)) {
    const A = Object.hasOwn(ACTIONS, q.act) ? ACTIONS[q.act] : null;
    if (!A) throw new Error(`${id}: no act "${q.act}" (have: ${Object.keys(ACTIONS).join(' ')})`);
    if (q.to !== undefined && !marks[q.to]) throw new Error(`${id}: ${q.act} to "${q.to}", and there is no such mark (have: ${Object.keys(marks).join(' ')})`);
    if (q.act === 'point' && !q.to) throw new Error(`${id}: point needs to, a mark`);
    if (A.back) { const v = backs(q.act, q.to ?? null, q.t, Math.min(D, q.t + (q.dur ?? A.dur[1])), { push: q.push, put: (x) => track.go(Math.max(0, q.t - 0.02), x, 0), sits: q.act === 'pushAway', what: `${id} p${q.p}` }); busy.push([q.t - 0.4, v.after + 0.8]); continue; }
    if (A.needs) { const at = standFor(q.act, q.to ?? null, q.t, `${id} p${q.p}`); if (!at) continue; const d = Math.abs(at.x - track.at(q.t).x), t = d > 4 ? q.t + d / PACE.walk : q.t; if (d > 4) track.go(q.t, at.x, PACE.walk); const dur = q.dur ?? A.dur[1]; act(q.act, at.to, t, dur, doing(at)); busy.push([q.t - 0.4, t + dur + 0.8]); continue; }
    let t = q.t; if (q.to && (A.near || q.near)) t = go(t, beside(q.to, t, q.near ?? A.near), q.pace === 'slow' ? PACE.slow : PACE.walk);
    const dur = q.dur ?? A.dur[1]; act(q.act, q.to ?? null, t, dur); busy.push([q.t - 0.4, t + dur + 0.8]);
  }
  if (rec.stage === false) return { acts, moments };

  const moves = who.main || rec.stage === true || rec.stage === 'pace', still = !FREE.has(rec.pose) || rec.on !== undefined || rec.seatY !== undefined || rec.rungY !== undefined || Boolean(rec.gesture);
  for (const s of rec.path ?? []) if (s.act === undefined) { const t = clock.at(s.p, s.f ?? 0), far = s.x !== undefined ? Math.abs(s.x - home(t - 0.01).x) / (s.speed ?? rec.speed ?? 24) : 0; if (STAYS.some((k) => s[k] !== undefined)) busy.push([t - 0.6, t + Math.max(5, far + 1)]); else if (far) busy.push([t - 0.6, t + far + 0.6]); }
  /** is the chapter's own pose at this moment one to act out of? */
  const loose = (/** @type {number} */ t) => { let p = rec.pose, g = rec.gesture; for (const s of rec.path ?? []) if (clock.at(s.p, s.f ?? 0) <= t) { if (s.pose !== undefined) p = s.pose; if (s.gesture !== undefined) g = s.gesture; } return FREE.has(p) && !g; };

  // ---- in and out
  const first = Math.min(D, ...busy.filter((q) => q[1] > 0).map((q) => q[0])), last = Math.max(0, ...busy.filter((q) => q[0] < D).map((q) => q[1])), there = !rec.p;
  const sideOf = (/** @type {any} */ v, /** @type {number} */ x, /** @type {number} */ k) => { const s = v === 'left' ? -1 : v === 'right' ? 1 : hash(k) < 0.5 ? -1 : 1, fits = (/** @type {number} */ q) => x + q * DOORSTEP > edges(x)[0] + 12 && x + q * DOORSTEP < edges(x)[1] - 12; return fits(s) ? s : typeof v !== 'string' && fits(-s) ? -s : 0; };
  let from = 0, until = D;
  const wantsIn = rec.enter ?? (who.main && there && !still && D >= 24), wantsOut = rec.exit ?? (who.main && there && !still && D >= 40);
  if (wantsIn && first > DOORSTEP / PACE.walk + 0.8) {
    const x = home(0).x, s = sideOf(rec.enter, x, 901);
    if (s) { track.go(-0.5, x + s * DOORSTEP, 0); const t = go(0.5, x, PACE.walk); moments.push({ who: id, t0: 0, t1: t, kind: 'enter', to: null, side: s }); from = t + 0.6; } else if (rec.enter) o.warn(`${id}: no room to come in from the ${rec.enter}: x ${Math.round(x)}, the world is 0 to ${playW}`);
  }
  if (wantsOut && last < D - DOORSTEP / PACE.walk - 1.4 && loose(D)) { until = D - DOORSTEP / PACE.walk - 0.9; }

  // ---- between: an act of a few seconds in every stretch of time that is free
  const spans = /** @type {number[][]} */ ([]); let t = from;
  for (const q of busy.sort((a, b) => a[0] - b[0])) { if (q[0] - t > 3) spans.push([t, Math.min(q[0], until)]); t = Math.max(t, q[1]); } if (until - t > 3) spans.push([t, until]);
  const used = /** @type {Record<string, number>} */ ({}), been = /** @type {Record<string, number>} */ ({}); let n = 0, strolled = -99;
  for (const [a, b] of spans) {
    let now = a + 0.4 + hash(n + 50) * 1.2;
    const beatNext = b < until - 1e-3;
    while (b - now > 3.2) {
      n++;
      const x = track.at(now).x, tense = o.tense(now), pace = PACE.walk, back = beatNext ? 1 : 0;
      if (!loose(now)) { now += 4; continue; }
      const near = Object.entries(marks).filter(([k, m]) => k !== id && !m.bay && !m.person && !m.bare && m.x >= edges(x)[0] && m.x < edges(x)[1] && (!m.window || (now >= m.window[0] && now + 5 < m.window[1])) && (m.depth ?? 0) < 3.4 && (m.depth ?? 0) > -0.6).map(([k]) => ({ k, d: Math.abs(xOf(k, now) - x) })).sort((p, q) => p.d - q.d);
      const people = Object.entries(marks).filter(([k, m]) => k !== id && m.person && m.met && Math.abs(xOf(k, now) - x) < 320 && (!m.window || (now >= m.window[0] && now + 4 < m.window[1]))).map(([k]) => k);
      const list = /** @type {{ name: string, to: string | null, cost: number, x: number }[]} */ ([]);
      for (const [name, A] of Object.entries(ACTIONS)) {
        if (A.said || (still && (A.near || A.set.pose))) continue;
        const dull = (used[name] ?? -99) > -1 ? Math.max(0, 40 - (now - used[name])) : 0, base = dull + hash(n * 31 + name.length * 7 + name.charCodeAt(0)) * 14;
        if (A.own) { list.push({ name, to: null, cost: base + 9 + (tense && ['wait', 'wipe'].includes(name) ? 20 : 0), x }); continue; }
        if (!A.near) { for (const q of [...near.slice(0, 3).map((v) => v.k), ...people.slice(0, 1)]) list.push({ name, to: q, cost: base + 4 + (been[`look:${q}`] ? 8 : 0), x }); continue; }
        if (!moves) continue;
        for (const q of near) {
          const m = marks[q.k], way = Boolean(m.empty); if (q.d > 300) break; if (way !== Boolean(A.way) || (m.depth ?? 0) > (A.way ? 3.4 : 1.2)) continue;
          const high = o.ground - m.y * 1; if (A.low && high > A.low * (size / 62)) continue; if (name === 'reach' && (high > size * 1.15 || high < size * 0.45)) continue;
          const to = beside(q.k, now, A.near), walk = Math.abs(to - x) / pace; if (Math.abs(to - x) > 12 && (tense || now < strolled + 14)) continue; if (now + walk + A.dur[0] + (back ? Math.abs(to - home(b).x) / PACE.walk : 0) > b) continue;
          list.push({ name, to: q.k, cost: base + (been[q.k] ?? 0) * 12 - Math.min(8, walk * 2), x: to });
        }
      }
      // (nothing to go to: he stays where he is. Nobody walks up and down for no reason, unless the chapter says so: stage: 'pace')
      if (rec.stage === 'pace' && !tense && !still && (used.pace ?? -99) < now - 16) { const d = (hash(n + 400) < 0.5 ? -1 : 1) * (70 + Math.round(hash(n + 500) * 60)), to = keep(x + d, x); if (Math.abs(to - x) > 50 && now + Math.abs(to - x) / pace + 3 + (back ? Math.abs(to - home(b).x) / PACE.walk : 0) < b) list.push({ name: 'lookRound', to: null, cost: 6 + hash(n + 600) * 10, x: to }); }
      const best = list.sort((p, q) => p.cost - q.cost)[0]; if (!best) break;
      const A = ACTIONS[best.name], t0 = now, arrive = Math.abs(best.x - x) > 4 ? go(now, best.x, pace) : now; if (arrive > now) { moments.push({ who: id, t0: now, t1: arrive, kind: 'walk', to: best.to }); used.pace = strolled = now; }
      const dur = Math.min(b - arrive - 0.2, A.dur[0] + hash(n + 300) * (A.dur[1] - A.dur[0])); act(best.name, best.to, arrive, dur);
      used[best.name] = arrive; if (best.to) { been[best.to] = (been[best.to] ?? 0) + 1; been[`look:${best.to}`] = 1; }
      now = arrive + dur + 1.2 + hash(n + 700) * 2.2; if (now <= t0) break;
    }
    // back to where the chapter wants him when it goes on
    if (beatNext && moves) { const x = home(b).x, d = Math.abs(track.at(b).x - x), own = (rec.path ?? []).some((/** @type {any} */ s) => s.x !== undefined); if (!own && (d < 200 || o.tense(b - 0.1))) { /* (no reason to go back: the picture finds him where he is) */ } else if (d > 12) { const t0 = Math.max(a, b - d / PACE.walk - 0.3); track.go(t0, x, PACE.walk); for (const q of acts) if (q.staged && q.t1 > t0 && q.t0 < t0) q.t1 = t0; } }
  }
  if (until < D) {
    const x = track.at(until).x, s = sideOf(rec.exit, x, 902);
    if (s) { for (const q of acts) if (q.t1 > until && q.t0 < until) q.t1 = until; track.go(until, x + s * DOORSTEP, PACE.walk); moments.push({ who: id, t0: until, t1: D, kind: 'leave', to: null, side: s }); } else if (rec.exit) o.warn(`${id}: no room to go out to the ${rec.exit}`);
  }
  return { acts, moments };
}
/** a step of the path with one of these is the chapter's own business: nothing is laid over it */
const STAYS = ['x', 'pose', 'gesture', 'lookAt', 'dir', 'hold', 'expr', 'emote'];
