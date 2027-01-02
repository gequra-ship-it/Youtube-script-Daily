// @ts-check
// says — the picture shows what is being said. A chapter binds words to picture facts:
//
//   says: [{ p: 2, words: 'put his ear to the wood', f: 0.61, f1: 0.68, who: 'ed', act: 'listen', on: 'door' },
//          { p: 2, words: 'The dog was under the kitchen table', f: 0.4, f1: 0.52, thing: 'dog', on: 'table' }]
//
//   words      as they stand in the script: film_check.mjs looks them up, says where they are (f, f1) and when they are spoken
//   f, f1      where they begin and end, as shares of the paragraph. The page takes &says=<n>:<from>:<to>,... (chapter seconds, n: place in the list) before them
//   who, act   a person, and what he is doing while it is said (ACTIONS of staging.js): he is there and at it 0.3 s before the first word
//              who may be several: ['ruth', 'ed']
//   on, thing  marks: what he does it to, what else has to be in the picture
//   size       not nearer or wider than this, if it must be
//
// Everything named is in one picture from 0.3 s before the words to their end. Beats keep their own pictures: what is said inside one has to be in them.

import { ACTIONS, serves } from './staging.js';

/** the picture is there this long before the words, s */
export const AHEAD = 0.3;
const KEYS = new Set(['p', 'words', 'f', 'f1', 'who', 'act', 'on', 'thing', 'size', 'at', 'note']);
const norm = (/** @type {string} */ w) => w.toLowerCase().replace(/[\u2018\u2019]/g, "'").replace(/[^a-z0-9']/g, '').replace(/^'+|'+$/g, '');

/** Where words stand in a paragraph, by length of the words and the pauses at the stops: shares 0..1, or null @param {string} text @param {string} words @returns {[number, number] | null} */
export function spanOf(text, words) {
  const all = text.split(/\s+/).filter(Boolean), key = all.map(norm), want = words.split(/\s+/).map(norm).filter(Boolean); if (!want.length) return null;
  const long = all.map((w) => w.length + 1.5 + (/[.!?]["'\u201d\u2019]?$/.test(w) ? 7 : /[,;:\u2014]["'\u201d\u2019]?$/.test(w) ? 3 : 0)), sum = long.reduce((a, b) => a + b, 0);
  for (let i = 0; i + want.length <= key.length; i++) if (want.every((w, k) => key[i + k] === w)) { const a = long.slice(0, i).reduce((x, y) => x + y, 0), b = a + long.slice(i, i + want.length).reduce((x, y) => x + y, 0); return [a / sum, b / sum]; }
  return null;
}

/** The facts of a chapter with their seconds, in order. @param {any[]} list @param {any} clock @param {URLSearchParams} query @param {(m: string) => void} warn */
export function bindSays(list, clock, query, warn, marks = {}) {
  const given = new Map((query.get('says') ?? '').split(',').filter(Boolean).map((v) => { const q = v.split(':').map(Number); if (q.length !== 3 || q.some((n) => !Number.isFinite(n))) throw new Error(`says: "${v}": <n>:<from>:<to>, chapter seconds`); return [q[0], q]; }));
  return list.map((q0, n) => {
    for (const k of Object.keys(q0)) if (!KEYS.has(k)) throw new Error(`says p${q0.p}: no key "${k}" (have: ${[...KEYS].join(' ')})`);
    const q = readFact(q0, marks);
    if (!(q.p >= clock.first && q.p < clock.last + 1)) throw new Error(`says p${q.p}: this chapter holds paragraphs ${clock.first} to ${clock.last}`);
    if (!q.who && !q.on && !q.thing) throw new Error(`says p${q.p} "${q.words ?? ''}": who, on or thing: what is to be seen`);
    if (q.act && !q.who) throw new Error(`says p${q.p} "${q.words ?? ''}": act needs who`);
    const all = [q.who ?? []].flat(), g = given.get(n), timed = Boolean(g) || q.f !== undefined; if (!timed) warn(`says p${q.p} "${q.words ?? ''}": no time (f, f1): taken for the whole paragraph`);
    const t0 = g ? g[1] : clock.at(q.p, q.f ?? 0), t1 = Math.max(t0 + 0.8, g ? g[2] : q.f1 !== undefined ? clock.at(q.p, q.f1) : q.f !== undefined ? Math.min(t0 + 3.5, clock.at(Math.floor(q.p) + 1)) : clock.at(Math.floor(q.p) + 1));
    return { ...q, who: all[0], whos: all, spans: /** @type {Record<string, number[]>} */ ({}), n, t0, t1: Math.min(t1, clock.duration), timed };
  }).sort((a, b) => a.t0 - b.t0);
}

/**
 * Pictures for the facts: one each, over its words. What lies in a beat is left to it.
 * @param {any[]} facts @param {number[][]} beats [from, to] @param {Record<string, any>} marks @param {{ W: number, H: number, duration: number, warn: (m: string) => void }} o
 */
export function shotsOf(facts, beats, marks, o) {
  const out = /** @type {any[]} */ ([]); let now = 0;
  for (const q of facts) {
    let a = Math.max(now, q.t0 - AHEAD), b = q.t1; for (const [x, y] of beats) { if (a >= x && a < y) a = y; if (b > x && b <= y && a < x) b = x; if (a < x && b > y) b = x; }
    if (b - a < 0.9) { if (!beats.some(([x, y]) => q.t0 < y && q.t1 > x)) o.warn(`says p${q.p} "${q.words}": ${(b - a).toFixed(1)} s left for a picture`); continue; }
    const ids = [...q.whos, q.on, q.thing].filter(Boolean), bay = ids.find((id) => marks[id].bay); b = Math.min(o.duration, Math.max(b, a + 1.6)); for (const [x] of beats) if (a < x && b > x) b = x;
    const r = bay ? { p: q.p, type: 'insert', on: bay, keep: true } : group(q, ids, marks, (a + b) / 2, o);
    out.push({ t0: a, t1: b, r: { ...r, says: q.n, auto: false } }); now = b;
  }
  return out;
}
const LOW = new Set(['sitFloor', 'sitWall', 'sitHug', 'lookUnder', 'tend', 'drag', 'kneel', 'crouch', 'pushAway']);
/** sizes from near to wide, and the places the group may have in them: the first in which all of it can be seen is taken */
function group(q, ids, marks, t, o) {
  const box = ids.map((id) => { const m = marks[id], x = m.at ? m.at(t).x : m.x, w = (m.w ?? 30) / 2, h = m.h ?? 40, up = m.up ?? 0.5; if (LOW.has(q.act) && q.whos.includes(id)) { const feet = m.y + h * (1 - up); return { id, x, l: x - w * 1.5, r: x + w * 1.5, top: feet - h * 0.62, bottom: feet, y: m.y }; } return { id, x, l: x - w, r: x + w, top: m.y - h * up, bottom: m.y + h * (1 - up), y: m.y }; });
  // (who goes away backwards, or falls and pushes himself on, needs the floor behind him in the picture)
  for (const v of box) { const s = q.spans?.[v.id]; if (s) { v.l = Math.min(v.l, s[0]); v.r = Math.max(v.r, s[1]); } }
  const l = Math.min(...box.map((v) => v.l)), r = Math.max(...box.map((v) => v.r)), top = Math.min(...box.map((v) => v.top)), bottom = Math.max(...box.map((v) => v.bottom)), on = q.who ?? q.thing ?? q.on, me = box[ids.indexOf(on)], tries = /** @type {any[]} */ ([]);
  for (const [size, z] of /** @type {[string, number][]} */ (q.size ? [[q.size, 0]] : [['insert', 2.5], ['close', 2], ['medium', 1.5], ['full', 1.25], ['wide', 1]])) {
    const zoom = z || { insert: 2.5, close: 2, medium: 1.5, full: 1.25, wide: 1 }[size] || 1, cw = o.W / zoom, ch = o.H / zoom; if (zoom > 1 && !q.size && ((r - l) > cw * 0.72 || (bottom - top) > ch * 0.84 || (q.who && zoom > (ACTIONS[q.act]?.back ? 1.5 : 2)))) continue;
    for (const d of [0, 0.1, -0.1, 0.2, -0.2]) { const x = 0.5 + d + (me.x - (l + r) / 2) / cw, room = (r - l) / cw / 2; if (0.5 + Math.abs(d) + room > 0.97 && d) continue; tries.push({ size, at: [x, 0.53 + (me.y - (top + bottom) / 2) / ch] }); }
  }
  return { p: q.p, type: 'hold', on, when: t, also: ids.filter((id) => id !== on), ...(q.whos.length && q.on ? { behind: q.on } : {}), tries, ...tries[0] };
}

// ---- what a paragraph says that can be seen: for film_check.mjs
/** verbs one can see, the act that shows them ('' : none yet) */
const DOES = /** @type {[RegExp, string][]} */ ([
  [/\b(?:scrambl\w+|scuttl\w+|crawl\w*|crab\w+|push\w* (?:my|him|her|our|them)sel\w+|shov\w+ (?:my|him|her|our|them)sel\w+) (?:\w+ )?(?:back\w*|away)\b/, 'pushAway'], [/\b(?:fell|falls?|falling|went|toppl\w+|tumbl\w+) (?:over )?back(?:wards?)?\b|\bstumbl\w+\b|\b(?:tripped|lost (?:my|his|her|their|our) (?:footing|balance))\b/, 'fallBack'],
  [/\bback(?:ed|s|ing)? (?:slowly )?(?:away|off|out of)\b|\bstep(?:ped|s|ping)? back(?:wards?)?\b|\b(?:took|takes?|taking) (?:a|one|two|three|another|a few) (?:slow |small )?steps? back\b|\bwalk(?:ed|s|ing) backwards?\b/, 'backAway'],
  [/\b(?:arms? (?:a?round)|hugg\w+|hug) (?:my|his|her|their|our|the) knees\b/, 'sitHug'], [/\b(?:sat|sit|sits|sitting|slid down)\b[^.!?]*\bbacks? (?:to|against) /, 'sitWall'], [/\bears? (?:to|against|on) the\b|\blisten(?:ed|ing|s)?\b/, 'listen'], [/\b(?:sat|sit|sits|sitting)\b[^.!?]*\b(?:floor|ground|steps?)\b/, 'sitFloor'],
  [/\bbacks? (?:to|against|on) (?:the|our|his|her|my) (?:door|wood|gate|hatch)\b/, 'backDoor'], [/\bbacks? (?:to|against) the\b/, 'sitWall'], [/\b(?:hands?|fingers|thumb) (?:was |were |went |stayed )?(?:on|to|at|round|around) the (?:latch|handle|knob|doorknob|bolt|lock)\b/, 'latch'],
  [/\b(?:held|hold|holding|push\w*|lean\w*|shov\w*|braced)\b[^.!?]*\b(?:door|gate|hatch)\b(?: shut| closed)?|\bshoulders? (?:to|against) the (?:door|wood|gate)\b/, 'holdDoor'], [/\b(?:look\w*|peer\w*|bent|check\w*) (?:down )?(?:under|underneath|beneath)\b/, 'lookUnder'],
  [/\b(?:pulled|dragged|yanked|hauled) (?:him|her|me|them|us|\w+) (?:back|away|off)\b/, 'pullBack'], [/\b(?:carried|carrying|carry)\b[^.!?]*\b(?:stretcher|coffin|box|crate|chest|body|between)\b/, 'carryEnd'], [/\b(?:dragged|dragging|drags|drag)\b/, 'drag'],
  [/\b(?:knelt|kneels?|kneeling|bent) (?:down )?(?:beside|by|over|next to) (?:him|her|me|them|the (?:man|woman|body|boy|girl))\b/, 'tend'], [/\b(?:sat|sits|sitting) (?:down )?(?:at|round|around) the (?:\w+ )?table\b/, 'table'], [/\b(?:sat|sits|sitting) (?:down|up|at|on|in|by)\b/, 'sit'],
  [/\b(?:knelt|kneels?|kneeling|on (?:my|his|her|their|our) knees)\b/, 'kneel'], [/\b(?:crouch\w*|squat\w*|bent down|hid|hiding|hides?)\b/, 'crouch'], [/\bknock(?:ed|s|ing)?\b/, 'knock'], [/\b(?:point(?:ed|s|ing) (?:at|to))\b/, 'point'],
  [/\b(?:wrote|writes?|writing|signed)\b/, 'write'], [/\b(?:read|reads|reading) (?:it|the|a|my|his|her|out)\b/, 'read'], [/\b(?:phoned|dialled|dialed|picked up the (?:phone|receiver)|on the phone)\b/, 'phone'], [/\b(?:reached|touched|grabbed|opened|locked|unlocked|picked up|pulled|pushed|hand on the|hands on the)\b/, 'reach'],
  [/\b(?:peered|peeked|looked (?:through|out of|under|behind)|through the (?:window|keyhole|glass))\b/, 'peer'], [/\b(?:looked|stared|watched|looking|staring|watching) (?:at|up|down|for)\b/, 'look'], [/\b(?:handed|gave) (?:me|him|her|us|them)\b/, 'give'],
  [/\b(?:lay|lying|lies|slept|asleep|sleeping)\b/, 'lie'], [/\b(?:ran|running|runs)\b/, ''], [/\b(?:climbed|climbing)\b/, ''], [/\b(?:fell|falling|falls)\b/, ''], [/\b(?:carried|carrying|dragged|dragging)\b/, ''], [/\b(?:broke|broken|cracked|came in|burst|swung|leaned)\b/, ''],
]);
/** other words for kinds and marks */
const ALSO = /** @type {Record<string, string>} */ ({ wood: 'door', latch: 'door', doorway: 'door', doorstep: 'step', phone: 'telephone', receiver: 'telephone', couch: 'sofa', stove: 'stove', oven: 'stove', lamp: 'lamp', flashlight: 'torch', puppy: 'dog', hound: 'dog', kitten: 'cat', truck: 'truck', windows: 'window', stairs: 'stairs', staircase: 'stairs' });

const ALIAS = /** @type {Record<string, string>} */ ({ carry: 'carryEnd' });
/** the nearest way to do it with this thing: an ear goes flat on a door and sidelong on anything else @param {string} act @param {string} words @param {any} m @param {string} id */
function refine(act, words, m, id) {
  const way = m && !m.person && /door|gate|hatch/i.test(`${id} ${m.kind ?? ''}`), low = words.toLowerCase();
  if (act === 'listen') return way ? 'earDoor' : m && /\bear/.test(low) ? 'earWall' : act; if (act === 'reach' && way && /latch|handle|knob|bolt|lock/.test(low)) return 'latch';
  return act === 'sitFloor' && m && !m.person ? 'sitWall' : ALIAS[act] ?? act;
}
/** What the words say by themselves and the fact leaves out: who, what he does, and to what. act: false: he does nothing @param {any} q0 @param {Record<string, any>} marks */
export function readFact(q0, marks) {
  const q = { ...q0 }, words = String(q.words ?? ''), low = words.toLowerCase().replace(/\u2019/g, "'"); if (q.act === false) { delete q.act; return q; }
  const names = Object.entries(marks).filter(([, m]) => !m.bay), found = /** @type {string[]} */ ([]), folk = /** @type {string[]} */ ([]);
  for (const w0 of words.split(/\s+/)) { const w = norm(w0).replace(/'s$/, ''), one = w.replace(/(?<=[^s])s$/, ''), k = [w, one, ALSO[w], ALSO[one]].filter(Boolean), hit = names.find(([id]) => k.includes(id.toLowerCase())) ?? names.find(([id, m]) => !m.person && k.some((v) => id.replace(/\d+$/, '') === v || m.kind === v || (m.kind ?? '').split('_').pop() === v)); if (hit && !found.includes(hit[0]) && !folk.includes(hit[0])) (hit[1].person ? folk : found).push(hit[0]); }
  if (!q.who && !q.thing && !q.on) { if (folk.length) q.who = folk.length > 1 ? folk : folk[0]; else if (found.length) [q.thing, q.on] = found; if (q.on === undefined) delete q.on; }
  if (!q.who && !q.thing && folk.length && DOES.some(([re]) => re.test(low))) q.who = folk.length > 1 ? folk : folk[0];
  if (!q.who) return q;
  const whos = [q.who].flat(), act = q.act ?? DOES.find(([re]) => re.test(low))?.[1]; if (!act) return q;
  // ('Ed backed away from Ruth': one goes, the other is what he goes from)
  if (ACTIONS[act]?.back && !q0.who && whos.length === 2 && !/\band\b|^we\b/.test(low)) { q.who = whos[0]; q.on ??= whos.pop(); }
  const things = found.filter((id) => id !== q.thing), other = folk.filter((id) => !whos.includes(id)); let on = q.on ?? q.thing; const done = (/** @type {string | undefined} */ id) => refine(act, words, id ? marks[id] : null, id ?? '');
  if (on === undefined) { const need = ACTIONS[done(things[0])]?.needs, pick = need === 'person' ? whos[1] ?? other[0] : things.find((id) => !need || serves(need, id, marks[id], 40)); if (pick && !(whos.length > 1 && pick === whos[1])) { q.on = pick; on = pick; } }
  const name = done(on); if (name === 'table' && q0.on === undefined) delete q.on; // (table and chair come with who sits there)
  if (q.act !== undefined || ACTIONS[name]) q.act = name;
  return q;
}
/** What one person has to do of it: whoever is pulled, carries in front or is dragged has a part of his own @param {any[]} facts @param {string} id @param {Record<string, any>} marks */
export function partsOf(facts, id, marks) {
  /** the side with more room @type {(x: number, edges: number[]) => number} */ const way = (x, [a, b]) => (b - x >= x - a ? 1 : -1), back = (/** @type {number} */ x, /** @type {number[]} */ e) => -way(x, e);
  return facts.flatMap((q) => {
    const A = ACTIONS[q.act], i = q.whos.indexOf(id);
    // (from whom somebody backs away stands where he is, and is placed first)
    if (A?.back && i < 0 && (q.on ?? q.thing) === id) { const { act, on, thing, ...rest } = q; return [{ ...rest, still: true }]; }
    if (!A || A.needs !== 'person') return i >= 0 ? [q] : [];
    const other = q.whos[1] ?? (q.on && marks[q.on]?.person ? q.on : q.thing), low = String(q.words ?? '').toLowerCase(), set = q.act === 'carryEnd' ? { hold: /coffin|box|crate|chest/.test(low) ? 'longbox' : 'stretcher', ...(/\bempty\b/.test(low) ? { load: false } : {}) } : {};
    if (i === 0) return [{ ...q, on: other, set, ...(A.mate ? { way: q.act === 'drag' ? back : way } : {}) }]; if (id === other && A.mate) return [{ ...q, act: A.mate, mate: q.act, set: {}, way: q.act === 'drag' ? back : way }]; return i > 0 && !A.mate ? [q] : [];
  });
}
const stem = (/** @type {string} */ w) => w.replace(/'s$/, '').replace(/(?<=[^s])s$/, '');
/** parts of ids that name nothing one can point at */
const NOT_A_NAME = new Set(['lead', 'far', 'near', 'big', 'small', 'old', 'new', 'left', 'right', 'back', 'front', 'one', 'two', 'three', 'mid', 'end', 'low', 'high', 'open', 'closed', 'own', 'the', 'hero', 'inner', 'outer', 'top', 'set', 'who', 'man', 'men', 'woman', 'line', 'light', 'hand', 'figure', 'wall', 'floor']);
/** The words a thing or a person of a chapter goes by: its id, its kind or role (the last part of each, without numbers) and `called: ['bowl', 'copper']` @param {any} q a record of people, objects, actors or inserts */
export const termsOf = (q) => [...new Set([...['id', 'kind'].flatMap((k) => { const v = String(q[k] ?? '').toLowerCase().replace(/[\d:]+/g, ''); return [v.split('_').filter(Boolean).pop() ?? '', v]; }), ...[q.called ?? []].flat().map((/** @type {string} */ v) => v.toLowerCase())].map(stem).filter((v) => v.length > 2 && !v.includes('_') && !NOT_A_NAME.has(v)))];
/** When the narrator names something that is there: '<second>:<word>,...' for &names=, so that the picture of that moment can be of it (director.js) @param {any} C the chapter @param {[string, number, number][][]} words its paragraphs, each word with its seconds */
export function namesOf(C, words) {
  const all = new Set(['people', 'objects', 'actors', 'inserts'].flatMap((k) => (C[k] ?? []).flatMap(termsOf))), out = /** @type {string[]} */ ([]), at = /** @type {Record<string, number>} */ ({});
  for (const p of words) for (const [w0, t] of p) { const w = norm(w0).replace(/'s$/, ''), k = [w, stem(w), ALSO[w], ALSO[stem(w)]].map((v) => v && stem(v)).find((v) => v && all.has(v)); if (!k || t - (at[k] ?? -9) < 2.5) continue; at[k] = t; out.push(`${Math.round(t * 10) / 10}:${k}`); }
  return out.join(',');
}
/** The words of a paragraph with seconds, when nobody has listened to them yet: shared out by their length @param {string} text @param {number} from @param {number} to @returns {[string, number, number][]} */
export function spreadWords(text, from, to) {
  const all = text.split(/\s+/).filter(Boolean), long = all.map((w) => w.length + 1.5 + (/[.!?]["'\u201d\u2019]?$/.test(w) ? 7 : /[,;:\u2014]["'\u201d\u2019]?$/.test(w) ? 3 : 0)), sum = long.reduce((a, b) => a + b, 0) || 1; let t = from;
  return all.map((w, i) => { const a = t; t += (long[i] / sum) * (to - from); return [w, a, t]; });
}
/** What can be seen of a paragraph. @param {string} text @param {Set<string>} kinds names of things and animals, each word of them @param {string[]} ids marks of the chapter @returns {{ things: string[], acts: { verb: string, act: string, words: string, thing: boolean }[] }} */
export function concreteOf(text, kinds, ids) {
  const has = (/** @type {string} */ s) => { const found = new Set(); for (const w0 of s.split(/\s+/)) { const w = norm(w0).replace(/'s$/, ''), one = w.replace(/(?<=[^s])s$/, ''), k = ALSO[w] ?? ALSO[one] ?? (kinds.has(w) ? w : kinds.has(one) ? one : ids.includes(w) ? w : ids.includes(one) ? one : ''); if (k) found.add(k); } return [...found]; };
  const acts = /** @type {any[]} */ ([]);
  for (const s of text.match(/[^.!?]+[.!?]*["'\u201d]?/g) ?? []) { const low = s.toLowerCase().replace(/\u2019/g, "'"); for (const [re, act] of DOES) { const m = re.exec(low); if (m) { acts.push({ verb: m[0].trim(), act, words: s.trim(), thing: has(s).length > 0 }); break; } } }
  return { things: has(text), acts };
}
