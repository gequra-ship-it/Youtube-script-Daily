// @ts-check
// Staging: what people do between the moments the script names. Nobody stands through a chapter in one pose.
//
//   people: [{ id: 'hero', x: 420, enter: 'left', exit: 'right', path: [{ p: 3, act: 'reach', to: 'drawer' }, { p: 4, f: 0.5, act: 'crouch' }] }]
//
//   act, to, dur   a step of the path that is an act of ACTIONS: to a mark (an object, a door, a person), for dur seconds. Acts that need to be near walk there first
//   enter, exit    'left' | 'right': from which side of the picture they come in, to which they go · false: they are there, they stay.
//                  The first of the people comes in and goes by itself, when the chapter leaves it the time
//   stage          false: nothing is added, only what the chapter says · true: also for the second person (walks as well)
//
// What is added follows the paragraphs: a few seconds of every one, an act that was not seen lately, to something that stands near. It keeps off the beats,
// the signs, the follows and every step the chapter itself gives; whoever went somewhere is back in his place before a beat.

/**
 * What one can do. near: px he stands beside it (walks there first) · dur: s · set: what the body is told, `to` in it is the mark · clip: the name of the
 * movement in sets/motion.js, for whoever draws the body (state.act, state.actT) · own: needs nothing to do it with · way: only for doors and windows · low: px over the floor at most
 */
export const ACTIONS = /** @type {Record<string, { clip: string, dur: number[], near?: number, own?: boolean, way?: boolean, thing?: boolean, low?: number, away?: boolean, said?: boolean, set: any }>} */ (Object.freeze({
  lookRound: { clip: 'lookRound', dur: [3.2, 4.4], own: true, set: { gesture: 'lookRound' } },
  look:      { clip: 'look_at', dur: [2.6, 4], set: { gesture: 'shade', lookAt: 'to', dir: 'to' } },
  point:     { clip: 'point', dur: [2, 2.8], said: true, set: { gesture: { name: 'point', aim: 'to' }, lookAt: 'to', dir: 'to' } },
  study:     { clip: 'think', dur: [3.4, 5], near: 24, thing: true, set: { gesture: 'think', lookAt: 'to', dir: 'to' } },
  reach:     { clip: 'reach', dur: [2.4, 3.2], near: 17, thing: true, set: { gesture: { name: 'reach', aim: 'to' }, lookAt: 'to', dir: 'to' } },
  crouch:    { clip: 'crouch', dur: [3.4, 4.8], near: 19, thing: true, low: 44, set: { pose: 'crouch', lookAt: 'to', dir: 'to' } },
  kneel:     { clip: 'kneelWork', dur: [3.4, 4.8], near: 19, said: true, set: { pose: 'kneel', lookAt: 'to', dir: 'to' } },
  peer:      { clip: 'peek', dur: [3, 4], near: 30, way: true, set: { gesture: 'peek', lookAt: 'to', dir: 'to' } },
  listen:    { clip: 'listen', dur: [3, 4.2], near: 34, way: true, set: { gesture: 'listen', lookAt: 'to', dir: 'to' } },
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
/** px a second: a calm walk, and one that is careful */
export const PACE = Object.freeze({ walk: 48, slow: 24 });
/** px from the place somebody takes to the edge of the picture he comes in by: a third of it and his own width */
const DOORSTEP = 184;
/** poses out of which an act may be added */
const FREE = new Set(['stand', 'walk', undefined]);

/**
 * @param {{ id: string, rec: any, track: any, home: (t: number) => { x: number, walking: boolean }, main: boolean, size: number }} who home: where the chapter itself has him
 * @param {{ marks: Record<string, any>, clock: any, duration: number, playW: number, bounds?: (x: number) => number[], seed: number, busy: number[][], ground: number, tense: (t: number) => boolean, warn: (m: string) => void }} o busy: [from, to] where nothing is added
 * @returns {{ acts: any[], moments: { who: string, t0: number, t1: number, kind: string, to: string | null }[] }}
 */
export function stagePerson(who, o) {
  const { id, rec, track, home, size } = who, { marks, clock, duration: D, playW, seed } = o, acts = /** @type {any[]} */ ([]), moments = /** @type {any[]} */ ([]), busy = [...o.busy];
  const hash = (/** @type {number} */ i) => { let h = Math.imul(i + 1, 0x9E3779B1) ^ Math.imul(seed + 7, 0x85EBCA6B); h = Math.imul(h ^ (h >>> 15), 0xC2B2AE35); return ((h ^ (h >>> 13)) >>> 0) / 4294967296; };
  const xOf = (/** @type {string} */ to, /** @type {number} */ t) => { const m = marks[to]; return m.at ? m.at(t).x : m.x; }, edges = (/** @type {number} */ x) => o.bounds?.(x) ?? [0, playW];
  /** not out of the place he is in */
  const keep = (/** @type {number} */ x, /** @type {number} */ now) => { const [a, b] = edges(now); return Math.max(a + 24, Math.min(b - 24, Math.round(x))); };
  /** does it: [when it is over] @param {string} name @param {string | null} to @param {number} t @param {number} dur */
  const act = (name, to, t, dur) => {
    const A = ACTIONS[name], x = track.at(t).x, side = to ? Math.sign(xOf(to, t) - x) || 1 : track.at(t).dir, set = JSON.parse(JSON.stringify(A.set));
    for (const q of [set, set.gesture]) if (q && typeof q === 'object') for (const k of Object.keys(q)) if (q[k] === 'to') { if (k === 'dir') q[k] = side; else if (to) q[k] = to; else delete q[k]; } else if (q[k] === 'away') q[k] = -side;
    acts.push({ who: id, t0: t, t1: Math.min(D, t + dur), set: { ...set, act: A.clip }, staged: true }); moments.push({ who: id, t0: t, t1: Math.min(D, t + dur), kind: name, to });
  };
  /** goes there: the second he arrives @param {number} t @param {number} x @param {number} pace */
  const go = (t, x, pace) => { const now = track.at(t).x, to = keep(x, now), d = Math.abs(to - now); if (d < 5) return t; track.go(t, to, pace); return t + d / pace; };
  /** nobody stands in somebody else */
  const taken = (/** @type {number} */ x, /** @type {number} */ t, /** @type {string} */ to) => Object.entries(marks).some(([k, m]) => k !== id && k !== to && m.person && !m.depth && (!m.window || (t >= m.window[0] && t < m.window[1])) && Math.abs(xOf(k, t) - x) < 22);
  const beside = (/** @type {string} */ to, /** @type {number} */ t, /** @type {number} */ near) => { const x = xOf(to, t), from = track.at(t).x, gap = near + Math.min(40, (marks[to].w ?? 0) / 2), a = x - gap, b = x + gap; if (taken(a, t, to) !== taken(b, t, to)) return taken(a, t, to) ? b : a; return Math.abs(a - from) <= Math.abs(b - from) ? (a < edges(x)[0] + 24 ? b : a) : b > edges(x)[1] - 24 ? a : b; };

  // ---- what the chapter asks for itself
  for (const q of [...(rec.path ?? [])].filter((s) => s.act !== undefined).map((s) => ({ ...s, t: clock.at(s.p, s.f ?? 0) })).sort((a, b) => a.t - b.t)) {
    const A = Object.hasOwn(ACTIONS, q.act) ? ACTIONS[q.act] : null;
    if (!A) throw new Error(`${id}: no act "${q.act}" (have: ${Object.keys(ACTIONS).join(' ')})`);
    if (q.to !== undefined && !marks[q.to]) throw new Error(`${id}: ${q.act} to "${q.to}", and there is no such mark (have: ${Object.keys(marks).join(' ')})`);
    if (q.act === 'point' && !q.to) throw new Error(`${id}: point needs to, a mark`);
    let t = q.t; if (q.to && (A.near || q.near)) t = go(t, beside(q.to, t, q.near ?? A.near), q.pace === 'slow' ? PACE.slow : PACE.walk);
    const dur = q.dur ?? A.dur[1]; act(q.act, q.to ?? null, t, dur); busy.push([q.t - 0.4, t + dur + 0.8]);
  }
  if (rec.stage === false) return { acts, moments };

  const moves = who.main || rec.stage === true, still = !FREE.has(rec.pose) || rec.on !== undefined || rec.seatY !== undefined || rec.rungY !== undefined || Boolean(rec.gesture);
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
  const used = /** @type {Record<string, number>} */ ({}), been = /** @type {Record<string, number>} */ ({}); let n = 0;
  for (const [a, b] of spans) {
    let now = a + 0.4 + hash(n + 50) * 1.2;
    const beatNext = b < until - 1e-3;
    while (b - now > 3.2) {
      n++;
      const x = track.at(now).x, tense = o.tense(now), pace = tense ? PACE.slow : PACE.walk, back = beatNext ? 1 : 0;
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
          const to = beside(q.k, now, A.near), walk = Math.abs(to - x) / pace; if (now + walk + A.dur[0] + (back ? Math.abs(to - home(b).x) / PACE.walk : 0) > b) continue;
          list.push({ name, to: q.k, cost: base + (been[q.k] ?? 0) * 12 - Math.min(8, walk * 2), x: to });
        }
      }
      // (nothing to go to: some steps, and a look from there)
      if (moves && !still && (used.pace ?? -99) < now - 16) { const d = (hash(n + 400) < 0.5 ? -1 : 1) * (70 + Math.round(hash(n + 500) * 60)), to = keep(x + d, x); if (Math.abs(to - x) > 50 && now + Math.abs(to - x) / pace + 3 + (back ? Math.abs(to - home(b).x) / PACE.walk : 0) < b) list.push({ name: 'lookRound', to: null, cost: 6 + hash(n + 600) * 10, x: to }); }
      const best = list.sort((p, q) => p.cost - q.cost)[0]; if (!best) break;
      const A = ACTIONS[best.name], t0 = now, arrive = Math.abs(best.x - x) > 4 ? go(now, best.x, pace) : now; if (arrive > now) { moments.push({ who: id, t0: now, t1: arrive, kind: 'walk', to: best.to }); used.pace = now; }
      const dur = Math.min(b - arrive - 0.2, A.dur[0] + hash(n + 300) * (A.dur[1] - A.dur[0])); act(best.name, best.to, arrive, dur);
      used[best.name] = arrive; if (best.to) { been[best.to] = (been[best.to] ?? 0) + 1; been[`look:${best.to}`] = 1; }
      now = arrive + dur + 1.2 + hash(n + 700) * 2.2; if (now <= t0) break;
    }
    // back to where the chapter wants him when it goes on
    if (beatNext && moves) { const x = home(b).x, d = Math.abs(track.at(b).x - x); if (d > 12) { const t0 = Math.max(a, b - d / PACE.walk - 0.3); track.go(t0, x, PACE.walk); for (const q of acts) if (q.staged && q.t1 > t0 && q.t0 < t0) q.t1 = t0; } }
  }
  if (until < D) {
    const x = track.at(until).x, s = sideOf(rec.exit, x, 902);
    if (s) { for (const q of acts) if (q.t1 > until && q.t0 < until) q.t1 = until; track.go(until, x + s * DOORSTEP, PACE.walk); moments.push({ who: id, t0: until, t1: D, kind: 'leave', to: null, side: s }); } else if (rec.exit) o.warn(`${id}: no room to go out to the ${rec.exit}`);
  }
  return { acts, moments };
}
/** a step of the path with one of these is the chapter's own business: nothing is laid over it */
const STAYS = ['x', 'pose', 'gesture', 'lookAt', 'dir', 'hold', 'expr', 'emote'];
