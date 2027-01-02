#!/usr/bin/env node
// @ts-check
// film_check — the edit of an episode, checked without a browser and without a picture: every chapter's shots, people and marks as
// episode.js plans them, at the real length of the chapter.
//
//   node tools/check/film_check.mjs videos/<slug> [--chapter N] [--shots] [--seconds S] [--timing timing.json]
//   node tools/check/film_check.mjs videos/<slug> --chapter N --sheet out.png [--cols 5]     the middle of every shot, drawn on the CPU, as the film crops it
//        --at 3,20,41     these moments instead · --at 12:13.5:8     8 moments from 12 to 13.5 s (a beat, a walk) · --cuts     every cut: its last and its first frame
//        --tones          what the palette does to each of them: how far the picture is from the light before the snap, and where it turns to another hue
//   node tools/check/film_check.mjs videos/<slug> --chapter N --cost     ms a frame of everything but the GPU, shot by shot
//   node tools/check/film_check.mjs videos/<slug> --cues [out.json]      what is heard, and when: for the mixer
//   --chapter takes a number, a name or the start of one (biome_). The foundation lab is always as its tables are now.
//
//        every sheet also says how quiet, how one-coloured and how deep its pictures are (VISUAL.md D: flat, hue2, p95)
//   node tools/check/film_check.mjs videos/<slug> --read [--chapter N] [--sheet out.png]     is it bright and clear enough for a phone? One picture of every shot and of every sentence that
//        names something, drawn on the CPU (half a second each). Errors: a normal picture under the light of episodes 1 and 2 (READ), a named person or thing that does not stand out from
//        what is behind it, a chapter of one tone. Dark on purpose, and so not asked: dread, a blow and the quiet before it, what is revealed, who tells it, inserts
//        --flash          every jump of light: the frames before and after each cut and lamp step. Error: over 60 luma across half the picture twice in a second
//
// From VISUAL.md section E, chapters of 60 s and more: median shot 9 s or less, near pictures (close, insert, face) 25 % of the time or more, no still over 6 s that
// has nothing in it, a face every 90 s (only with portraits on). Signs: one balloon at a time, none in a picture larger than medium. Over the whole
// episode: blows 90 s apart or more, never the same shape twice running, the motif three times.
//
// Errors (exit 1): shots that do not tile the chapter, a shot over 20 s, the same mark and size twice running, a jolt under 40 px, a
// move or walk that ends long before its shot, a frame in which nothing at all can move for more than 6 s, an unknown mark, kind or
// role (the plan throws), somebody off the floor or outside the world, a shot of a person whose head is not in the picture, or who
// is not there, a picture whose thing cannot be seen ("target not seen": covered by what is nearer, out of the picture, or nothing stands there), the same framing
// twice within 60 s. Notes: things to look at. Times: timing.json of the last narration of this script (render.py --voice-only), where every word has its
// second, else the words of the script at 2.15 a second.

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createHash } from 'node:crypto';
import { concreteOf, namesOf, spanOf, spreadWords } from '../../pixelcore/sets/says.js';
import { cacheDir } from '../build/store.mjs';
import { saysOf } from '../build/word_clock.mjs';
import { ACTIONS, latchOf } from '../../pixelcore/sets/staging.js';
import { dotsOf } from '../../pixelcore/sets/horror.js';
import { createPerson } from '../../pixelcore/sets/people.js';
import { MOODS } from '../../pixelcore/sets/places/moods.js';
import { installDomShim } from '../../pixelcore/scripts/node-run.mjs';

const HERE = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(HERE, '..', '..');
/** words a second of the narrator, pauses included */
const WPS = 2.15;
/** how long a picture may hold in which nothing can move, s */
const FROZEN = 6;

function args(/** @type {string[]} */ argv) {
  const o = /** @type {any} */ ({ dir: '', chapter: null, shots: false, seconds: 0, timing: '', sheet: '', cols: 0, at: null, cuts: false, flash: false, tones: false, cost: false, cues: null });
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i], next = () => { if (argv[i + 1] === undefined) throw new Error(`${a} needs a value`); return argv[++i]; };
    if (a === '--chapter') { o.chapter = next(); if (Number.isFinite(+o.chapter)) o.chapter = +o.chapter; } else if (a === '--cuts') o.cuts = true; else if (a === '--tones') o.tones = true; else if (a === '--flash') o.flash = true; else if (a === '--read') o.read = true; else if (a === '--cost') o.cost = true; else if (a === '--cues') o.cues = argv[i + 1]?.endsWith('.json') ? next() : '-'; else if (a === '--shots') o.shots = true; else if (a === '--seconds') o.seconds = Number(next());
    else if (a === '--timing') o.timing = next(); else if (a === '--sheet') o.sheet = next(); else if (a === '--cols') o.cols = Number(next());
    else if (a === '--at') o.at = next().split(',').flatMap((q) => { const [t0, t1, n] = q.split(':').map(Number); return t1 === undefined ? [t0] : Array.from({ length: n || 8 }, (_, k) => t0 + ((t1 - t0) * k) / Math.max(1, (n || 8) - 1)); }); else if (!a.startsWith('-')) o.dir = a; else throw new Error(`unknown option ${a}`);
  }
  if (!o.dir) throw new Error('film_check: which folder? node tools/check/film_check.mjs videos/<slug>');
  return o;
}

/** acts that must touch what they are about, and with what */
const TOUCH = /** @type {Record<string, 'hand' | 'head'>} */ ({ latch: 'hand', earDoor: 'head', earWall: 'head' });

/** the paragraphs of the episode's script, or null */
function textOf(/** @type {string} */ dir) {
  const used = path.join(ROOT, 'scripts', 'daily', 'used'), slug = path.basename(dir);
  let file = '';
  try { const own = JSON.parse(fs.readFileSync(path.join(dir, 'video.json'), 'utf8')).script; if (own) file = path.join(dir, own); } catch { /* no video.json */ }
  if (!file && fs.existsSync(used)) { const f = fs.readdirSync(used).find((q) => q.startsWith(`${slug}__`)); if (f) file = path.join(used, f); }
  if (!file || !fs.existsSync(file)) return null;
  const body = fs.readFileSync(file, 'utf8').split('=== 1부: TTS 입력용 전문 ===')[1]?.split(/^=== .* ===\s*$/m)[0];
  return body ? body.trim().split(/\n\s*\n/).map((p) => p.trim()).filter(Boolean) : null;
}

/** seconds of a chapter and where its paragraphs start @param {any} c a chapter of film.json @param {any} o */
export function clockOf(c, o) {
  const real = o.timing?.chapters?.find((/** @type {any} */ q) => q.id === c.id);
  if (real && !o.seconds) return { seconds: real.seconds, extra: real.extra, from: 'timing.json', words: real.words };
  const [a, b] = c.paras ?? [1, 1];
  if (!c.paras) return { seconds: o.seconds || c.seconds || 24, extra: c.extra ?? '', from: 'no paragraphs' };
  const w = Array.from({ length: b - a + 1 }, (_, i) => o.words?.[a - 1 + i] ?? 45), sum = w.reduce((x, y) => x + y, 0), seconds = o.seconds || c.seconds || sum / WPS;
  let t = 0;
  const pt = w.map((n) => { const at = t; t += (n / sum) * seconds; return Math.round(at * 100) / 100; });
  return { seconds: Math.round(seconds * 100) / 100, extra: [c.extra, `p0=${a}`, `pt=${pt.join(',')}`].filter(Boolean).join('&'), from: c.seconds ? 'film.json' : o.words ? 'words' : '45 words a paragraph' };
}

/** The plan of a page: its createMysteryFilm() call, caught. @param {string} page the scene.js @param {string} search @returns {Promise<any>} */
export async function planOf(page, search) {
  installDomShim(`?${search}`);
  const g = /** @type {any} */ (globalThis);
  let got = null;
  g.__filmSink = (/** @type {any} */ q) => { got = q; };
  try { await import(`${pathToFileURL(page).href}?${search}&n=${planOf.n++}`); } finally { delete g.__filmSink; }
  if (!got) throw new Error(`${page} made no film (runEpisode or createMysteryFilm)`);
  return got;
}
planOf.n = 0;

/** All that can be said about a planned chapter. @param {any} film what planOf() caught @param {{ evalShot: any, auditShots: any, frameOf: any }} lib */
export function judge(film, lib) {
  const { shots, duration, W, H, worldW, worldH, seed } = film, plan = film.cfg.plan ?? null;
  const errors = /** @type {string[]} */ ([]), notes = /** @type {string[]} */ ([]);
  if (!shots?.length) return { errors: ['no shots (cameraKeys: a sample)'], notes, seconds: 0 };
  const a = lib.auditShots(shots, duration, { W, H, minShots: plan ? plan.C.minShots ?? Math.floor(duration / 11) : 0 });
  errors.push(...a.errors); notes.push(...a.notes);
  const t0 = (/** @type {any} */ s) => s.t0 ?? s.u0 * duration, t1 = (/** @type {any} */ s) => s.t1 ?? s.u1 * duration;
  const name = (/** @type {any} */ s, /** @type {number} */ i) => `shot ${i + 1} (p${s.p ?? '?'} ${t0(s).toFixed(1)}-${t1(s).toFixed(1)} s ${s.type} ${s.on ?? ''} ${s.size ?? ''})`;
  let frozen = 0, dark = 0, longDark = 0;
  /** who is in a shot, in px of the picture: [left, top, right, bottom, head row] */
  const seen = (/** @type {any} */ q, /** @type {any} */ st, /** @type {number} */ t) => {
    const l = q.lane, [sx, sy] = l.shift(st.camX, st.camY), x = q.track.at(t).x + sx - st.camX, feet = l.y + sy - st.camY + (q.rec.dy ?? 0), low = ['sit', 'drive', 'row', 'kneel', 'crouch'].includes(q.rec.pose), lying = ['sleep', 'lie'].includes(q.rec.pose);
    const high = l.size * (lying ? 0.25 : low ? 0.75 : 1), cw = W / st.zoom, ch = H / st.zoom, x0 = Math.max(0, Math.min(W - cw, st.focusX * W - cw / 2)), y0 = Math.max(0, Math.min(H - ch, st.focusY * H - ch / 2));
    return { left: x - 8 - x0, right: x + 8 - x0, top: feet - high - y0, bottom: feet - y0, head: feet - high * 0.9 - y0, cw, ch };
  };
  const there = (/** @type {any} */ q, /** @type {number} */ m) => (plan ? plan.present(q, m) : true);
  shots.forEach((/** @type {any} */ s, /** @type {number} */ i) => {
    const a0 = t0(s), a1 = t1(s), mid = (a0 + a1) / 2, n = Math.max(1, Math.round((a1 - a0) * 24));
    let last = '', still = 0, worst = 0;
    const people = plan ? plan.people.filter((/** @type {any} */ q) => there(q, mid)) : [];
    for (let f = 0; f < n; f++) {
      const t = a0 + (f + 0.5) / 24, st = lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), key = `${st.camX},${st.camY},${st.zoom}`;
      dark = st.cutFade > 0.5 && !s.black ? dark + 1 : 0; longDark = Math.max(longDark, dark);
      let alive = key !== last || Boolean(s.black);
      if (!alive && plan) {
        alive = Boolean(s.closeup) || Boolean(s.bay && plan.inserts.find((/** @type {any} */ q) => q.id === s.bay)?.def.draw);
        if (!alive && !s.bay) {
          alive = people.some((/** @type {any} */ q) => { const b = seen(q, st, t); return b.right > 0 && b.left < b.cw; })
            || (plan.objects ?? []).some((/** @type {any} */ q) => { if (!(q.def?.draw || q.def?.then || q.def?.movers) || !there({ id: q.id, window: q.window, mark: q.mark ?? plan.marks[q.id] }, mid)) return false; const m = plan.marks[q.id]; if (!m) return false; const x = (m.at ? m.at(t).x : m.x) * (q.lane?.p ?? 1) + (q.lane?.shift(st.camX, st.camY)[0] ?? 0) - st.camX; return x > -90 && x < W + 90; })
            || plan.effects.some((/** @type {any} */ q) => q.whole && (!q.window || (t >= q.window[0] && t < q.window[1]))) || plan.places.some((/** @type {any} */ b) => b.def.movers)
            || [...plan.actors, ...plan.effects].some((/** @type {any} */ q) => { if (!there(q, mid)) return false; const x = (q.mark.at ? q.mark.at(t).x : q.mark.x) * q.lane.p + q.lane.shift(st.camX, st.camY)[0] - st.camX; return x > -60 && x < W + 60; });
        }
      } else if (!alive) alive = st.walking;
      still = alive ? 0 : still + 1; worst = Math.max(worst, still); last = key;
    }
    worst /= 24;
    if (worst > FROZEN) { frozen += worst; (plan ? errors : notes).push(`${name(s, i)}: ${plan ? 'nothing can move' : 'the camera and the walker stand'} for ${worst.toFixed(1)} s`); }
    if (!plan || s.bay || s.black) return;
    if (!s.on && !s.beat && !people.some((/** @type {any} */ q) => { const st = lib.evalShot(shots, mid, duration, W, H, worldW, worldH, seed), b = seen(q, st, mid); return b.right > 4 && b.left < b.cw - 4; })) notes.push(`${name(s, i)}: a picture of nothing: no person in it, and no row says what it is about`);
    // what it is about is really seen: in the picture, and nothing nearer before it (sets/sight.js)
    if (plan.sight && s.on) {
      const g = plan.sight.shot(s, plan.marks), all = `${name(s, i)}: target not seen: ${g.why}`;
      if (g.lost && !(s.row?.keep && !s.beat)) errors.push(all); else if (!g.ok) notes.push(`${name(s, i)}: ${g.why}`); else if (g.px < 10 && s.zoom > 1.3) notes.push(`${name(s, i)}: ${s.on} is ${Math.round(g.px)} px high`);
    }
    // the one a shot is about is there, and the face is in the picture
    const who = plan.people.find((/** @type {any} */ q) => q.id === (s.who ?? s.on));
    if (!who) return;
    if (s.part === 'empty' || s.part === 'black') return;
    if (s.beat !== 'cold' && !s.blow && !there(who, mid)) { errors.push(`${name(s, i)}: ${who.id} is not there then (p ${JSON.stringify(who.rec.p)})`); return; }
    for (const t of s.coming ? [a1 - 0.1] : s.going ? [a0 + 0.1] : [a0 + 0.1, mid, a1 - 0.1]) {
      const b = seen(who, lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), t), room = 3;
      if (b.right < room || b.left > b.cw - room) { (t === mid || s.coming || s.going ? errors : notes).push(`${name(s, i)}: ${who.id} is out of the picture at ${t.toFixed(1)} s`); break; }
      if (b.head < room || b.head > b.ch - room) { errors.push(`${name(s, i)}: the head of ${who.id} is cut off`); break; }
      if (t === mid && ['wide', 'full'].includes(s.size) && b.bottom > b.ch + 1 && !who.lane.depth) notes.push(`${name(s, i)}: the feet of ${who.id} are cut off in a ${s.size} shot`);
    }
  });
  if (longDark / 24 > (shots.some((/** @type {any} */ s) => s.cut === 'act') ? 0.85 : 0.25)) errors.push(`near-black for ${(longDark / 24).toFixed(2)} s at a cut`);
  if (plan) {
    // black between two pictures says that time or the place has changed: seldom
    const dips = shots.filter((/** @type {any} */ s, /** @type {number} */ i) => i && (s.cut === 'dip' || s.cut === 'act')); for (let i = 2; i < dips.length; i++) if (t0(dips[i]) - t0(dips[i - 2]) < 30) { notes.push(`${name(dips[i], shots.indexOf(dips[i]))}: the third dip to black within 30 s: cut: 'hard' inside a scene`); i += 2; }
    // a torch shines on what its picture is about (episode.js beamsOf turns him and the light to it; the chapter's own dir says otherwise)
    for (const [k, b] of Object.entries(plan.beams ?? {})) if (/** @type {any} */ (b).against) { const [id, i] = k.split(':'); notes.push(`${name(shots[Number(i)], Number(i))}: ${id} has his back to "${/** @type {any} */ (b).to}" and the torch in his hand: turned to it; write dir: ${/** @type {any} */ (b).dir}`); }
    for (const q of plan.people) {
      const x = /** @type {number[]} */ ([]);
      for (let t = 0; t <= duration; t += 0.5) if (!q.window || (t >= q.window[0] && t < q.window[1])) x.push(q.track.at(t).x / q.lane.p);
      if (x.length && !q.lane.depth && (Math.min(...x) < 0 || Math.max(...x) > plan.playW)) errors.push(`${q.id}: walks out of the world (x ${Math.round(Math.min(...x))} to ${Math.round(Math.max(...x))}, the world is 0 to ${plan.playW})`);
      if (q.rec.dy && !q.rec.on) notes.push(`${q.id}: stands ${q.rec.dy} px beside the floor on purpose (dy)`);
      if (!q.lane.depth && (q.lane.y > worldH - 4 || q.lane.y < 60)) errors.push(`${q.id}: the floor row ${q.lane.y} is not in the picture (world ${worldH} px high)`);
      if (plan.space && Math.abs(plan.space.laneAt(plan.space.lane + q.lane.depth).y - q.lane.y) > 1.01) errors.push(`${q.id}: feet on row ${q.lane.y}, the floor of that lane is ${plan.space.laneAt(plan.space.lane + q.lane.depth).y.toFixed(1)}`);
      if (q.lane.size < 14) notes.push(`${q.id}: ${q.lane.size.toFixed(0)} px tall at depth ${q.lane.depth}: too small to read as a person`);
    }
    for (const q of [...plan.actors, ...plan.effects]) if (!q.whole && !q.lane.depth && (q.mark.x < -80 || q.mark.x > plan.playW + 80)) errors.push(`${q.id}: at x ${Math.round(q.mark.x)}, outside the world`);
    const named = plan.people.filter((/** @type {any} */ q) => !q.rec.shadow), hero = plan.people.find((/** @type {any} */ q) => q.id === plan.lead);
    if (!plan.leadNamed && (named.length || (plan.C.rows ?? []).some((/** @type {any} */ r) => r.beat && r.who))) errors.push(`no lead is named, and ${named[0]?.id ?? 'somebody'} is in the chapter: lead: '<role>' of the episode or the chapter (whose story it is), or lead: null for none`);
    else if (named.length && !hero && (plan.C.lead ?? plan.EP.lead)) notes.push(`the lead (${plan.C.lead ?? plan.EP.lead}) is not among the people of this chapter: lead: null says so on purpose`);
    for (const q of plan.people.filter((/** @type {any} */ v) => v.rec.shadow && v.rec.pose === 'narrate')) {
      const on = shots.filter((/** @type {any} */ s) => s.on === q.id), times = /** @type {number[][]} */ ([]); for (const s of on) { const last = times[times.length - 1]; if (last && t0(s) - last[1] < 0.05) last[1] = t1(s); else times.push([t0(s), t1(s)]); }
      const big = on.find((/** @type {any} */ s) => lib.SIZES && (lib.SIZES[s.size] ?? 1) > 1.5); if (big) errors.push(`${name(big)}: who tells it is shown near: wide or medium`);
      const row = on.find((/** @type {any} */ s) => s.beat !== 'narrator'); if (row) errors.push(`${name(row)}: who tells it has beats of his own: beat: 'narrator'`);
      if (times.length > 1) errors.push(`${q.id}: who tells it is shown ${times.length} times in this chapter: once`);
      for (const [a, b] of times) { if (b - a > 12.05) errors.push(`${q.id}: who tells it is shown for ${(b - a).toFixed(1)} s: 12 at most`); if (a > 20 && b < duration - 20) errors.push(`${q.id}: who tells it is shown at ${a.toFixed(0)} s: at the beginning or the end of a chapter`); }
    }
    for (const q of plan.people.filter((/** @type {any} */ v) => v.rec.shadow && v.rec.pose !== 'narrate')) {
      const on = shots.filter((/** @type {any} */ s) => s.on === q.id), near = on.filter((/** @type {any} */ s) => !s.beat && lib.SIZES && lib.SIZES[s.size] >= 1.5);
      if (near.length) errors.push(`${name(near[0])}: the shadow is shown near: wide pictures only`);
      if (q.lane.depth < 1) notes.push(`${q.id}: a shadow at depth ${q.lane.depth}: far off (2 or more) it stays somebody one is not sure to have seen`);
      const time = shots.filter((/** @type {any} */ s) => { const m = (t0(s) + t1(s)) / 2; if (s.bay || !there(q, m)) return false; const b = seen(q, lib.evalShot(shots, m, duration, W, H, worldW, worldH, seed), m); return b.right > 0 && b.left < b.cw; }).reduce((/** @type {number} */ n, /** @type {any} */ s) => n + t1(s) - t0(s), 0);
      if (time > duration * 0.15) notes.push(`${q.id}: the shadow is in the picture ${Math.round((time / duration) * 100)} % of the time: seldom (15 % at most)`);
    }
    if (hero && shots.length > 5) {
      const n = shots.filter((/** @type {any} */ s) => { const m = (t0(s) + t1(s)) / 2; if (s.closeup === hero.id) return true; if (s.bay || !there(hero, m)) return false; const b = seen(hero, lib.evalShot(shots, m, duration, W, H, worldW, worldH, seed), m); return b.right > 0 && b.left < b.cw; }).length;
      if (n < shots.length * 0.25) notes.push(`${hero.id} is in ${n} of ${shots.length} shots`);
    }
    const wide = shots.filter((/** @type {any} */ s) => s.size === 'wide' && !s.bay).length; if (wide > shots.length * 0.7) notes.push(`${wide} of ${shots.length} shots are wide: cut closer now and then`);
  }
  if (plan) style(film, lib, errors, notes, seen, name);
  return { errors, notes, frozen };
}

/** what popular films keep to, measured: VISUAL.md section E @param {any} film @param {any} lib @param {string[]} errors @param {string[]} notes @param {any} seen @param {any} name */
function style(film, lib, errors, notes, seen, name) {
  const { shots, duration: D, W, H, worldW, worldH, seed } = film, plan = film.cfg.plan, lax = plan.C.minShots === 1, len = (/** @type {any} */ s) => s.t1 - s.t0;
  const say = lax || D < 60 ? notes : errors, at = (/** @type {number} */ t) => lib.evalShot(shots, t, D, W, H, worldW, worldH, seed);
  if (!lax && D >= 60) {
    const med = pick(shots.map(len), 0.5), near = shots.reduce((/** @type {number} */ a, /** @type {any} */ s) => a + (s.bay || (s.zoom ?? 1) >= 2 || s.crash ? len(s) : s.ladder ? (len(s) * s.ladder.filter((/** @type {any} */ q) => q.zoom >= 2).length) / s.ladder.length : 0), 0) / D;
    if (med > 9) say.push(`the median shot is ${med.toFixed(1)} s, 9 at most`);
    if (near < 0.25) (near < 0.2 || D >= 120 ? say : notes).push(`near pictures (close, insert, closeup) fill ${Math.round(near * 100)} % of the time, 25 or more: give the cover objects with an id, inserts, or rows of size close`);
    let since = 0; if (plan.portraits) for (const s of shots) { since = s.closeup ? 0 : since + len(s); if (since > 90) { say.push(`${name(s, shots.indexOf(s))}: no face for ${since.toFixed(0)} s`); since = 0; } }
  }
  if (!lax) shots.forEach((/** @type {any} */ s, /** @type {number} */ i) => {
    if (len(s) <= 6.6 || s.beat || s.ladder || s.row?.long || s.move || s.walk) return;
    const st = at((s.t0 + s.t1) / 2), threat = [...plan.actors, ...plan.effects].some((/** @type {any} */ q) => { if (q.whole || !plan.present(q, (s.t0 + s.t1) / 2)) return false; const x = (q.mark.at ? q.mark.at(st.t).x : q.mark.x) * q.lane.p + q.lane.shift(st.camX, st.camY)[0] - st.camX; return x > 0 && x < W; });
    if (!threat) say.push(`${name(s, i)}: stands still for ${len(s).toFixed(1)} s and nothing threatens: 6 at most, or a drift`);
  });
  // signs
  const signs = plan.emotes, B = (/** @type {any} */ q) => plan.signOf?.(q.kind)?.balloon;
  signs.forEach((/** @type {any} */ q, /** @type {number} */ i) => {
    const who = plan.people.find((/** @type {any} */ c) => c.id === q.who), what = `"${q.kind}" over ${q.who} at ${q.t0.toFixed(1)} s`; let shown = 0, large = 0, n = 0;
    for (let t = q.t0 + 0.02; t < q.t1; t += 1 / 24, n++) { const st = at(t); if (st.bay || st.shot.black || !plan.present(who, (st.shot.t0 + st.shot.t1) / 2)) continue; const b = seen(who, st, t); if (b.right < 4 || b.left > b.cw - 4) continue; if (st.zoom > 1.5) large++; else shown++; }
    if (large) say.push(`${what}: the picture is larger than medium: a balloon belongs to small full figures`); else if (shown < n * 0.6) say.push(`${what}: seen for ${Math.round((shown / Math.max(1, n)) * 100)} % of its time`);
    for (const p of signs.slice(0, i)) { if (B(p) && B(q) && p.t1 > q.t0 + 1e-3) say.push(`${what}: there is a balloon over ${p.who} still: one at a time`); else if (q.t0 - p.t0 < 60 && i - signs.indexOf(p) === 1 && !(p.kind === '...' && p.who === q.who)) notes.push(`${what}: ${(q.t0 - p.t0).toFixed(0)} s after the one before (60 or more)`); }
    if (shots.some((/** @type {any} */ s) => s.type === 'follow' && s.who === q.who && s.t0 < q.t1 && s.t1 > q.t0)) notes.push(`${what}: in the middle of a follow: the body cannot stand still for it`);
  });
}
/** @param {number[]} a @param {number} q */
const pick = (a, q) => { const b = [...a].sort((x, y) => x - y); return b.length ? b[Math.min(b.length - 1, Math.floor(q * b.length))] : 0; };
/** blows over the whole episode @param {{ t: number, strength: number, shape: string, id: string }[]} blows @param {number} seconds */
function rhythm(blows, seconds) {
  const errors = /** @type {string[]} */ ([]), notes = /** @type {string[]} */ ([]), at = (/** @type {any} */ b) => `${b.id} ${Math.floor(b.t / 60)}:${String(Math.floor(b.t % 60)).padStart(2, '0')}`;
  blows.forEach((b, i) => { const a = blows[i - 1]; if (!a) return; if (b.t - a.t < 90) errors.push(`blows ${at(a)} and ${at(b)}: ${(b.t - a.t).toFixed(0)} s apart, 90 or more`); if (a.shape === b.shape && a.shape !== 'cut' && !(a.shape === 'struck' && a.on !== b.on)) errors.push(`blows ${at(a)} and ${at(b)}: both "${a.shape}": give one another hit (HITS of pixelcore/sets/blows.js)`); else if (a.shape === b.shape) notes.push(`blows ${at(a)} and ${at(b)}: both "${a.shape}"`); });
  // (six kinds: with more blows than that in half an hour one has to come back)
  blows.forEach((b, i) => { for (let k = i - 2; k >= 0 && k > i - 6 && b.t - blows[k].t < 1800; k--) if (blows[k].shape === b.shape) { notes.push(`blows ${at(blows[k])} and ${at(b)}: both "${b.shape}" within half an hour`); break; } });
  if (seconds > 1200) {
    const n = [1, 2, 3].map((k) => blows.filter((b) => b.strength === k).length), main = blows.find((b) => b.strength === 3), r = seconds / 3000;
    if (n[2] !== 1) notes.push(`${n[2]} main scares (strength 3): one`); else if (main && (main.t < seconds * 0.6 || main.t > seconds * 0.9)) notes.push(`the main scare is at ${Math.round((100 * main.t) / seconds)} % of the time: 70 to 85`);
    if (n[1] > Math.ceil(2 * r) || n[0] > Math.ceil(6 * r)) notes.push(`${n[1]} middle and ${n[0]} light blows: 1 to 2 and 4 to 6 in 50 minutes`);
  }
  return { errors, notes };
}

/** When the words of every fact are spoken, as the page wants it (says=n:from:to,...), and what is wrong with them @param {any} plan @param {string[]} text @param {boolean} known the render tools have said it already @param {any} [words] of timing.json: when each word is spoken in the finished narration */
function timesOf(plan, text, known, words) {
  if (words) { const got = saysOf(plan.C.says ?? [], words, plan.clock.first); return { errors: got.lost, says: got.says }; }
  const errors = /** @type {string[]} */ ([]), out = /** @type {string[]} */ ([]), two = (/** @type {number} */ v) => (Math.floor(v * 1000) / 1000).toString();
  // (the blows of a rendered film are where the voice left the hole: the words before them lie closer, those after them later)
  const was = plan.EP.chapters[plan.ch].rows ?? [], blows = (plan.C.rows ?? []).map((/** @type {any} */ r, /** @type {number} */ i) => ({ p: Math.floor(r.p), f: was[i]?.f ?? 0, t: plan.clock.at(r.p, r.f ?? 0), on: r.beat === 'startle' || r.beat === 'reveal' })).filter((/** @type {any} */ b) => b.on);
  const when = (/** @type {number} */ p, /** @type {number} */ f) => { const b = blows.find((/** @type {any} */ v) => v.p === p), a = plan.clock.at(p); return !b || b.f <= 0 ? plan.clock.at(p, f) : f < b.f + 0.02 ? a + Math.min(1, f / b.f) * (b.t - a) : Math.max(b.t + 1, plan.clock.at(p, f)); };
  (plan.C.says ?? []).forEach((/** @type {any} */ q, /** @type {number} */ n) => {
    const p = Math.floor(q.p), at = q.words ? spanOf(text[p - 1] ?? '', q.words) : null, name = `says p${q.p} "${q.words ?? ''}"`;
    if (!at) { errors.push(`${name}: these words are not in paragraph ${p}`); return; }
    const a = when(p, at[0]), b = when(p, at[1]); out.push(`${n}:${a.toFixed(3)}:${b.toFixed(3)}`);
    if (!known && (q.f === undefined || Math.abs(when(p, q.f) - a) > 1 || (q.f1 !== undefined && Math.abs(when(p, q.f1) - b) > 1))) errors.push(`${name}: write f: ${two(at[0])}, f1: ${two(at[1])}${q.f === undefined ? '' : ` (now ${q.f}${q.f1 === undefined ? '' : ` to ${q.f1}`})`}`);
  });
  return { errors, says: out.join(',') };
}
/** Is seen what is said? @param {any} got @param {any} lib @param {any} ACTIONS */
/** the moods of a film, chapter by chapter: what is too much of one, and too many @param {string[]} moods */
export function moodNotes(moods) {
  const notes = /** @type {string[]} */ ([]), all = new Set(moods), violet = moods.filter((m) => m === 'violet').length; let from = 0;
  moods.forEach((m, i) => { if (m !== moods[from]) from = i; if (m !== moods[i + 1] && i - from + 1 > 4) notes.push(`chapters ${from + 1} to ${i + 1} all have the mood "${m}": four running at most`); });
  if (all.size > 4) notes.push(`${all.size} moods in one film (${[...all].join(' ')}): four at most`); if (violet > 1) notes.push(`violet in ${violet} chapters: one at most`);
  return notes;
}
export function toldIs(got, lib, ACTIONS) {
  const plan = got.cfg.plan, { shots, duration, W, H, worldW, worldH, seed } = got, errors = /** @type {string[]} */ ([]), notes = /** @type {string[]} */ ([]);
  const body = (/** @type {string} */ id) => plan.people.find((/** @type {any} */ c) => c.id === id) ?? plan.actors.find((/** @type {any} */ c) => c.id === id) ?? { id, window: plan.marks[id].window ?? null };
  // an act that needs something is done at it, the right way round
  errors.push(...(plan.faults ?? [])); for (const a of plan.acts) if (a.at?.to) {
    const c = plan.people.find((/** @type {any} */ v) => v.id === a.who), m = plan.marks[a.at.to]; for (const t of [a.t0 + Math.min(0.5, (a.t1 - a.t0) / 3), a.t1 - 0.3]) { const w = c.track.at(t), off = w.x / c.lane.p - (m.at ? m.at(t).x : m.x) - a.at.dx; if (Math.abs(off) > 9) { errors.push(`${a.who}: ${a.set.act} at ${t.toFixed(1)} s: ${Math.round(Math.abs(off))} px away from where "${a.at.to}" is`); break; } }
  }
  for (const q of plan.says) {
    const name = `says p${q.p} "${q.words ?? ''}"`, missing = new Map(), had = new Set(); let idle = '', struck = 0;
    for (const t of [q.t0 + 0.02, (q.t0 + q.t1) / 2, q.t1 - 0.1]) {
      const st = lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), s = st.shot, mid = (s.t0 + s.t1) / 2, where = `${t.toFixed(1)} s (shot ${shots.indexOf(s) + 1}: ${s.beat ? `${s.beat} ${s.part}, ` : ''}${s.on ?? 'nothing'} ${s.bay ? 'insert' : s.size})`;
      const inBeat = /startle|dread|reveal/.test(s.beat ?? ''); if (inBeat) struck++;
      for (const id of [...q.whos, q.on, q.thing].filter(Boolean)) {
        const m = plan.marks[id]; let part = 0;
        if (m.bay) part = s.bay === id ? 1 : 0; else if (s.blow?.it === id) part = 1; else if (!s.bay && !s.black && ((inBeat && s.on === id) || plan.present(body(id), mid))) {
          const cw = W / st.zoom, x = ((m.at ? m.at(t).x : m.x) - st.camX - W / 2) * (m.par ?? 1) + W / 2 - (st.focusX * W - cw / 2), w = (m.w ?? 24) / 2; part = Math.max(0, Math.min(cw, x + w) - Math.max(0, x - w)) / (2 * w);
          // (who does something at a thing stands before it; in a blow it is enough that the picture is of it)
          if (part && plan.sight && !(inBeat && s.on === id)) { const seenOf = plan.sight.look(m, st, t).seen; part = id === q.on && q.whos.length && seenOf >= 0.1 ? part : Math.min(part, seenOf); }
        }
        if (part >= 0.35) had.add(id); else if (!missing.has(id)) missing.set(id, where);
      }
      for (const w of q.whos) if (q.act && !idle && !plan.acts.some((/** @type {any} */ a) => a.who === w && a.t0 <= t && a.t1 >= t && (a.set.act === ACTIONS[q.act]?.clip || a.said === ACTIONS[q.act]?.mate))) idle = `${w} does not ${q.act} at ${where}`;
    }
    // (words that fall into a blow: seen once in it is enough)
    for (const [id, where] of missing) if (!(struck && had.has(id))) errors.push(`${name}: ${id} is not in the picture at ${where}`);
    // the hand is on it, the ear is at it: within 3 dots for as long as it is said
    for (const a of TOUCH[q.act] && !idle ? plan.acts.filter((/** @type {any} */ v) => q.whos.includes(v.who) && v.said && v.at?.to && v.t0 <= q.t0 + 0.02 && v.t1 > q.t0) : []) {
      const c = plan.people.find((/** @type {any} */ v) => v.id === a.who), m = plan.marks[a.at.to], l = plan.laneOf(m.depth ?? 0), size = c.lane.size, d = a.set.dir ?? 1; let off = 0, when = 0;
      for (const t of [q.t0, (q.t0 + q.t1) / 2, q.t1 - 0.1]) {
        const st = lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), [lx, ly] = l.shift(st.camX, st.camY), [px, py] = c.lane.shift(st.camX, st.camY), on = TOUCH[q.act] === 'hand' ? latchOf(m) : [-d * (m.real?.[0] ?? m.w) / 2, 0], X = (m.at ? m.at(t).x : m.x) * l.p + lx - px + on[0], Y = m.y + ly - py + on[1];
        const P = createPerson({ role: c.role ?? 'man', size }), y = c.lane.y + (c.rec.dy ?? 0), from = Math.max(a.t0, t - 1.5); P.reset(c.track.at(from).x, y);
        for (let s = from; s <= t; s += 1 / 24) P.update(1 / 24, { t: s, x: c.track.at(s).x, groundY: y, walking: c.track.at(s).walking, pose: 'stand', dir: d, z: 0.4, gesture: { t0: a.t0, ...(typeof a.set.gesture === 'string' ? { name: a.set.gesture } : { ...a.set.gesture, aim: [X, Y] }) } });
        dotsOf((/** @type {any} */ pen) => P.draw(pen, { ox: 0, oy: 0, z: 0.4, name: 'touch' }), true); const j = P.joint(TOUCH[q.act]), gap = TOUCH[q.act] === 'hand' ? Math.hypot(j.x - X, j.y - Y) : Math.max(0, (X - j.x) * d - size * 0.075); if (gap > off) { off = gap; when = t; }
      }
      if (off > 3) errors.push(`${name}: the ${TOUCH[q.act] === 'hand' ? 'hand' : 'ear'} of ${a.who} is ${Math.round(off)} dots away from ${a.at.to} at ${when.toFixed(1)} s (3 or less): more room there, or another side`);
    }
    if (idle) (/startle|dread|reveal/.test(idle) ? notes : errors).push(`${name}: ${idle}`);
  }
  return { errors, notes };
}
/** words that name kinds of things and mean something else most of the time */
const VAGUE = new Set('a of the old set stand light post dark big small board box set lift frame close left right open wall work works line play bar fall small long hand back front night water ground head one two three'.split(' '));
/** every paragraph: what can be seen of it, beside what is shown @param {any} got @param {string[]} text */
function paragraphs(got, text) {
  const plan = got.cfg.plan, kinds = new Set([...plan.kinds.things, ...plan.kinds.animals].flatMap((/** @type {string} */ k) => k.split('_')).filter((/** @type {string} */ w) => w.length > 2 && !VAGUE.has(w))), lines = /** @type {string[]} */ ([]), notes = /** @type {string[]} */ ([]);
  for (let p = plan.clock.first; p <= plan.clock.last; p++) {
    const t = text[p - 1]; if (!t) continue; const q = concreteOf(t, kinds, Object.keys(plan.marks)), a = plan.clock.at(p), b = plan.clock.at(p + 1), said = plan.says.filter((/** @type {any} */ v) => Math.floor(v.p) === p);
    const on = got.shots.filter((/** @type {any} */ s) => s.t0 < b - 0.3 && s.t1 > a + 0.3).map((/** @type {any} */ s) => `${s.beat && s.beat !== s.part ? `${s.part}:` : ''}${s.on ?? '-'}${s.row?.says !== undefined ? '*' : ''}`);
    lines.push(`  p${p}  ${q.things.join(' ') || '-'} | ${q.acts.map((v) => `${v.verb}${v.act ? ` (${v.act})` : ' (no act)'}`).join(', ') || '-'} | says ${said.length} | ${on.join(' ')}`);
    const bare = q.acts.filter((v) => !said.some((/** @type {any} */ s) => s.words && spanOf(v.words, s.words)));
    if (bare.length && !said.length) notes.push(`p${p} has something one can see and no says: ${bare.slice(0, 3).map((v) => `"${v.words.length > 70 ? `${v.words.slice(0, 67)}...` : v.words}"${v.act ? ` (${v.act})` : ''}`).join(' ')}`);
  }
  return { lines, notes };
}

/** a line a shot */
const table = (/** @type {any[]} */ shots, /** @type {number} */ D) => shots.map((s, i) => `  ${String(i + 1).padStart(3)} ${(s.t0 ?? s.u0 * D).toFixed(1).padStart(6)} ${((s.t1 ?? s.u1 * D) - (s.t0 ?? s.u0 * D)).toFixed(1).padStart(5)}s p${String(s.p ?? '-').padEnd(4)} ${String(s.type).padEnd(8)} ${String(s.on ?? '').padEnd(16)} ${String(s.size ?? s.zoom ?? '').padEnd(8)} x ${s.x0}${s.angle ? `  ${s.angle}` : ''}${s.auto ? '  (auto)' : ''}${s.cut === 'dip' ? '  dip' : ''}`).join('\n');

/** dots that a scare has to change between the last quiet picture and the one that stands, without the light that went down and without who it comes for */
export const SEEN = 250;      // (100 for the three that one hears)
/** How many dots of a picture are other ones, once the light of the whole has been taken out. was, now: 0xAABBGGRR, framed alike @param {Uint32Array} was @param {Uint32Array} now @param {number} w @returns {{ n: number, fell: number, gain: number }} fell: dots of its lower half that lost 40 luma and more */
export function changed(was, now, w) {
  const lum = (/** @type {number} */ c) => 0.2126 * (c & 255) + 0.7152 * ((c >> 8) & 255) + 0.0722 * ((c >> 16) & 255), R = []; for (let i = 0; i < was.length; i += 7) { const a = lum(was[i]); if (a > 24) R.push(lum(now[i]) / a); }
  const gain = R.length ? Math.max(0.3, Math.min(1.2, R.sort((a, b) => a - b)[R.length >> 1])) : 1; let n = 0, fell = 0;
  for (let i = 0; i < was.length; i++) {
    const a = lum(was[i]), b = lum(now[i]); if (i > was.length / 2 && a * gain - b >= 40) fell++;
    // (who it comes for goes one tone down, 0.68 of his own: pixelcore/sets/episode.js, hushed())
    if (Math.abs(b - a * gain) > 16 && Math.abs(b - a * gain * 0.68) > 7) n++;
  }
  return { n, fell, gain };
}

/** every scare that is drawn (pixelcore/sets/blows.js): its last quiet picture, and the one that stands, by the same camera @param {any} film @returns {{ kind: string, was: number, now: number, p: any }[]} */
function scaresOf(film) {
  const S = /** @type {any[]} */ (film.shots).filter((s) => s.blow), out = []; for (const T of new Set(S.map((s) => s.blow.T))) { const at = S.filter((s) => s.blow.T === T && !s.black), q = at.filter((s) => s.blow.quiet).pop() ?? at[0], on = at.filter((s) => !s.blow.quiet && s.part === 'hit' && s.x0 === q?.x0 && s.zoom === q?.zoom).pop(); if (q && on) out.push({ kind: on.blow.kind, was: T - 0.06, now: on.t1 - 0.06, p: on.p }); }
  return out;
}

/** The moments a sheet shows, each with its words. @param {any} film @param {any} o @returns {{ t: number, say: string, mark?: number }[]} */
function momentsOf(film, o) {
  const D = film.duration, t0 = (/** @type {any} */ s) => s.t0 ?? s.u0 * D, t1 = (/** @type {any} */ s) => s.t1 ?? s.u1 * D, FR = 1 / 24, S = /** @type {any[]} */ (film.shots);
  const tell = (/** @type {number} */ t) => { let i = S.findIndex((s) => t < t1(s) - 1e-4); if (i < 0) i = S.length - 1; const s = S[i]; return `${i + 1}/${S.length} ${t.toFixed(2)}S P${s.p ?? '-'} ${s.beat ? `${s.beat}:${s.part}` : s.type} ${s.on ?? ''} ${s.size ?? (s.zoom ? `X${s.zoom}` : '')}${s.angle ? ` ${s.angle}` : ''}`; };
  if (o.read) return [...S.filter((s) => s.on && !s.black && !s.bay && t1(s) - t0(s) > 1).map((s) => (t0(s) + t1(s)) / 2), ...(film.cfg.plan?.says ?? []).map((/** @type {any} */ q) => (q.t0 + q.t1) / 2), ...scaresOf(film).flatMap((q) => [q.was, q.now])].sort((a, b) => a - b).filter((t, i, all) => !i || t - all[i - 1] > 0.25 || scaresOf(film).some((q) => q.was === t || q.now === t)).map((t) => ({ t, say: tell(t) }));
  if (o.at) return [...o.at].sort((a, b) => a - b).map((t) => ({ t, say: tell(t) }));
  if (o.cuts) return S.slice(1).flatMap((s, i) => [{ t: t0(s) - FR * 2, say: `${tell(t0(s) - FR * 2)} LAST`, mark: 1 }, { t: t0(s) + FR * 2, say: `${tell(t0(s) + FR * 2)} ${s.cut ?? ''} FIRST`, mark: i % 2 ? 2 : 3 }]);
  if (o.flash) { const ts = new Set(S.slice(1).map(t0)); for (const s of S) { const n = s.dim?.length ?? (s.light ? 4 : s.ladder?.length ?? 1); for (let i = 1; i < n; i++) ts.add(s.light ? t0(s) + 0.7 * i : t0(s) + ((t1(s) - t0(s)) * i) / n); if (s.crash) for (let i = 1; i < s.crash.length; i++) ts.add(t0(s) + (i * (s.crashF ?? 2)) * FR); } return [...ts].sort((a, b) => a - b).flatMap((t) => [{ t: Math.max(0, t - FR), say: tell(t - FR), mark: 1 }, { t: t + FR, say: tell(t + FR), mark: 2 }]); }
  // (a shot that is over in a moment shows its blow; one that comes closer shows where it ends)
  return S.flatMap((s) => { const a = t0(s), b = t1(s), ts = s.part === 'hit' || s.part === 'react' ? [a + (b - a) * 0.3] : s.ladder || s.dim ? [a + (b - a) * 0.15, b - (b - a) * 0.1] : s.type === 'reveal' ? [a + 0.5, b - 0.5] : [(a + b) / 2]; return ts.map((t) => ({ t, say: tell(t) })); });
}

/** What the palette did to a frame: the light before the snap against the picture. off: mean distance (OKLab x 100), bad: % of px more than 6 away or of another hue, hue: where most of those are @param {any} a @param {any} b */
function tonesOf(a, b, /** @type {(r: number, g: number, b: number) => ArrayLike<number>} */ lab) {
  let sum = 0, bad = 0, n = 0; const w = a.width, cells = new Int32Array(8 * 5);
  for (let y = 0; y < a.height; y += 2) for (let x = (y >> 1) & 1; x < w; x += 2) {
    const i = (y * w + x) * 4, p = Array.from(lab(a.data[i], a.data[i + 1], a.data[i + 2])), q = lab(b.data[i], b.data[i + 1], b.data[i + 2]), d = Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]) * 100, c0 = Math.hypot(p[1], p[2]), c1 = Math.hypot(q[1], q[2]);
    sum += d; n++; const turned = c1 > 0.025 && (p[1] * q[1] + p[2] * q[2]) < 0.6 * c0 * c1 && Math.hypot(p[1] - q[1], p[2] - q[2]) > 0.022;
    if (d > 6 || turned) { bad++; cells[Math.floor((y / a.height) * 5) * 8 + Math.floor((x / w) * 8)]++; }
  }
  const top = cells.indexOf(Math.max(...cells));
  return { off: sum / n, bad: (100 * bad) / n, at: [Math.round(((top % 8) + 0.5) * (w / 8)), Math.round((Math.floor(top / 8) + 0.5) * (a.height / 5))] };
}

/** How a picture is made (VISUAL.md D), at 320 x 180: flat: share of 8 x 8 blocks that are nearly even, hue2: share of its colour in the two strongest of twelve hues, p50, p95: luma @param {Uint32Array} px @param {number} w @param {number} h */
function lookOf(px, w, h) {
  const X = 320, Y = 180, L = new Float32Array(X * Y), hue = new Float64Array(12); let all = 0;
  for (let y = 0; y < Y; y++) for (let x = 0; x < X; x++) {
    const c = px[Math.floor((y + 0.5) * h / Y) * w + Math.floor((x + 0.5) * w / X)], r = c & 255, g = (c >> 8) & 255, b = (c >> 16) & 255, hi = Math.max(r, g, b), d = hi - Math.min(r, g, b); L[y * X + x] = 0.2126 * r + 0.7152 * g + 0.0722 * b;
    if (d > 8) { const q = hi === r ? ((g - b) / d + 6) % 6 : hi === g ? (b - r) / d + 2 : (r - g) / d + 4; hue[Math.floor(q * 2) % 12] += d; all += d; }
  }
  let flat = 0; for (let y = 0; y + 8 <= Y; y += 8) for (let x = 0; x + 8 <= X; x += 8) { let s = 0, q = 0; for (let v = 0; v < 8; v++) for (let u = 0; u < 8; u++) { const l = L[(y + v) * X + x + u]; s += l; q += l * l; } if (Math.sqrt(Math.max(0, q / 64 - (s / 64) ** 2)) < 3) flat++; }
  const top = [...hue].sort((a, b) => b - a), S = Float32Array.from(L).sort();
  let warm = 0, cool = 0; for (let y = 1; y < Y; y += 3) for (let x = 1; x < X; x += 3) { const c = px[Math.floor((y + 0.5) * h / Y) * w + Math.floor((x + 0.5) * w / X)], r = c & 255, g = (c >> 8) & 255, b = (c >> 16) & 255; if (r + g + b > 60) { if (r - b > 16) warm++; else if (b - r > 3 || (g - r > 8 && b > r)) cool++; } }
  const of = Math.floor(X / 3) * Math.floor(Y / 3);
  return { warm: warm / of, cool: cool / of, flat: flat / ((X / 8) * Math.floor(Y / 8)), hue2: all ? (top[0] + top[1]) / all : 1, p50: S[S.length >> 1], p95: S[Math.floor(S.length * 0.95)], deep: S.findIndex((v) => v > S[Math.floor(S.length * 0.95)] * 0.3) / S.length, luma: L };
}

/** The measure of a normal picture, taken from episodes 1 and 2 (qa/base_ep1.jpg, base_ep2.jpg, without their dark ones): p95 of the luma is 75 and more, 120 in the middle, p50 16 and more.
 * open: p95 under the open sky, where half of the picture is night */
export const READ = Object.freeze({ p95: 62, open: 50, p50: 14, apart: 7, both: 0.6, deep: 0.2, cones: [1, 2] });
/** beats in which it may be dark */
const DARK = /dread|startle|reveal|narrator|cold/;
/**
 * Does what the picture is of stand out from what is right behind it? Its own px (people and animals by their depth, things by their box) against a ring round them: how far
 * apart the two are in luma, and in colour. @param {any} film @param {any} lib @param {number} t @param {Uint32Array} px @param {Uint32Array} far the depth view, framed alike @param {number} w @param {number} h
 * @returns {{ id: string, apart: number, named: boolean }[]}
 */
export function standsOut(film, lib, t, px, far, w, h) {
  const plan = film.cfg.plan, { shots, duration, W, H, worldW, worldH, seed } = film, st = lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), s = st.shot; if (s.bay || s.black || DARK.test(s.beat ?? '')) return [];
  const now = plan.says.filter((/** @type {any} */ q) => t >= q.t0 - 0.05 && t <= q.t1 + 0.05), ids = [...new Set([...now.flatMap((/** @type {any} */ q) => [...q.whos, q.on, q.thing]), ...(now.length ? [] : [s.on])])].filter((id) => id && plan.marks[id] && !plan.marks[id].bay && !plan.marks[id].shadow && !plan.marks[id].bare), out = [];
  for (const id of ids) {
    const m = plan.marks[id], z = st.zoom, par = m.par ?? 1, mx = m.at ? m.at(t).x : m.x, X = ((mx - st.camX - W / 2) * par + W / 2 - st.focusX * W) * z + w / 2, top = (m.y - (m.h ?? 40) * (m.up ?? 0.5) - st.camY - st.focusY * H) * z + h / 2, high = (m.h ?? 40) * z, wide = (m.w ?? 24) * z, live = m.person || plan.actors.some((/** @type {any} */ a) => a.id === id);
    const pad = Math.round(Math.max(6, Math.min(26, wide * 0.3))), x0 = Math.round(X - wide / 2), x1 = Math.round(X + wide / 2), y0 = Math.round(top), y1 = Math.round(top + high); if (x1 < 8 || x0 > w - 8 || y1 < 8 || y0 > h - 8 || Math.min(x1, w) - Math.max(x0, 0) < (x1 - x0) * 0.3) continue;
    // (who lives has a depth of his own: that of the people, else the commonest one in the middle of his box that is not the commonest beside it)
    let own = -1; if (live) { const c = new Map(), d = new Map(); for (let y = Math.max(0, y0); y < Math.min(h, y1); y++) for (let x = Math.max(0, x0 - pad); x < Math.min(w, x1 + pad); x++) { const v = far[y * w + x] & 255, q = x >= x0 && x < x1 ? c : d; q.set(v, (q.get(v) ?? 0) + 1); } const lane = [...c].filter(([v, n]) => v > 145 && v < 175 && n > 24).sort((p, q) => q[1] - p[1])[0]; if (lane) own = lane[0]; else { let best = 0; for (const [v, n] of c) { const k = n / (1 + 2 * (d.get(v) ?? 0)); if (k > best && n > 24) { best = k; own = v; } } } }
    const A = /** @type {number[]} */ ([]), B = /** @type {number[]} */ ([]), yA = Math.max(0, y0 - (live ? 0 : Math.round(pad / 2))), yB = Math.min(h, y1);
    for (let y = yA; y < yB; y++) for (let x = Math.max(0, Math.round(x0 - pad)); x < Math.min(w, x1 + pad); x++) { const i = y * w + x; (live && own >= 0 ? (Math.abs((far[i] & 255) - own) <= 1 ? A : B) : x >= x0 && x < x1 && y >= y0 ? A : B).push(px[i]); }
    if (A.length < 30 || B.length < 30) continue;
    // (how far its dots are from the middle of what is round it, less how restless that is by itself: a dark thing in the dark and a busy one in a muddle are both near 0)
    const mid = [0, 8, 16].map((k) => B.reduce((v, c) => v + ((c >> k) & 255), 0) / B.length), off = (/** @type {number} */ c) => { const r = (c & 255) - mid[0], g = ((c >> 8) & 255) - mid[1], b = ((c >> 16) & 255) - mid[2], l = 0.2126 * r + 0.7152 * g + 0.0722 * b; return Math.hypot(l, Math.hypot(r - l, b - l) * 0.5); }, mean = (/** @type {number[]} */ q) => q.reduce((v, c) => v + off(c), 0) / q.length;
    out.push({ id, apart: Math.round((mean(A) - 0.4 * mean(B)) * 10) / 10, named: now.length > 0 });
  }
  return out;
}

/** How many cones of lamps that hang in the place a picture shows (they are the lights s3da… of the space) @param {any} film @param {any} lib @param {number} t @param {any} r */
function conesOf(film, lib, t, r) {
  const { shots, duration, W, H, worldW, worldH, seed } = film, st = lib.evalShot(shots, t, duration, W, H, worldW, worldH, seed), xs = /** @type {number[]} */ ([]);
  for (const l of (typeof r?.lights === 'function' ? r.lights() : r?.lights) ?? []) if (/^s3da/.test(l.name ?? '') && (l.scatter ?? 1) > 0.05 && l.intensity > 0.3) { const x = (l.x - st.camX - W / 2 - st.focusX * W) * st.zoom + W / 2, y = (l.y - st.camY - H / 2 - st.focusY * H) * st.zoom + H / 2; if (x > 6 && x < W - 6 && y < H * 0.8 && !xs.some((v) => Math.abs(v - x) < 8)) xs.push(x); }
  return xs.length;
}

/** Moments of a chapter, as the film will frame them, drawn by the page's own renderer on the CPU, with the edit as a line below them. */
async function sheet(/** @type {string} */ page, /** @type {string} */ search, /** @type {any} */ film, /** @type {any} */ o) {
  const { drawPage } = await import('../../pixelcore/scripts/preview.mjs'), { encodePNG } = await import('../../pixelcore/scripts/lib/png.mjs'), { expandFrame } = await import('../build/zoom.mjs'), { drawText } = await import('../../pixelcore/scripts/lib/image.mjs');
  const D = film.duration, all = momentsOf(film, o), pg = await drawPage(page, { params: search, timeout: 900 });
  const cols = Math.min(o.cols || (o.cuts ? 4 : all.length > 12 ? 5 : all.length > 4 ? 4 : Math.max(1, all.length)), all.length), rows = Math.ceil(all.length / cols), cw = 480, ch = 270, gap = 4, cap = 11, line = 14, TW = cols * (cw + gap) + gap, TH = rows * (ch + gap + cap) + gap + line, out = new Uint32Array(TW * TH).fill(0xff18120c);
  const cell = new Uint32Array(cw * ch), deep = new Uint32Array(cw * ch), lib = await import('../../pixelcore/sets/film.js'), img0 = { width: TW, height: TH, data: new Uint8Array(out.buffer) }, began = performance.now(), { hexToOklab } = await import('../../pixelcore/engine/gfx/palette.js'), memo = new Map(), tones = /** @type {any[]} */ ([]);
  const lab = (/** @type {number} */ r, /** @type {number} */ g, /** @type {number} */ b) => { const h = (r << 16) | (g << 8) | b; let v = memo.get(h); if (!v) memo.set(h, v = Array.from(hexToOklab(h))); return v; };
  const held = /** @type {Map<number, Uint32Array>} */ (new Map()), looks = /** @type {any[]} */ ([]), jumps = /** @type {number[]} */ ([]);
  // (in rising order: played on, not sought)
  for (let i = 0; i < all.length; i++) {
    await pg.frame({ to: Math.round(Math.max(0, Math.min(D - 0.02, all[i].t)) * 60) });
    const img = pg.view('final'), src = new Uint32Array(img.data.buffer, img.data.byteOffset, img.width * img.height), crop = /** @type {any} */ (globalThis).__shotZoom;
    expandFrame(src, img.width, img.height, crop, cell, cw, ch);
    for (const q of o.read ? scaresOf(film) : []) { if (q.was === all[i].t) held.set(q.was, cell.slice()); if (q.now === all[i].t && held.has(q.was)) { const d = changed(/** @type {Uint32Array} */ (held.get(q.was)), cell, cw); const least = /^(knock_inside|dead_phone|steps_overhead)$/.test(q.kind) ? SEEN * 0.4 : SEEN; if (d.n < least) console.log(`     x scare not seen: ${q.kind} (p${q.p}) changes ${d.n} dots of the picture at ${q.now.toFixed(1)} s (${least} or more): another x, or another scare`); else console.log(`     - scare ${q.kind} (p${q.p}): ${d.n} dots`); if (q.kind === 'windows' && d.fell < 40) console.log(`     - scare windows (p${q.p}): no light on the floor goes out under it (a place without a moon, or a window without a patch)`); } }
    const look = lookOf(cell, cw, ch); looks.push({ ...look, cones: conesOf(film, lib, all[i].t, pg.px ?? pg.renderer), black: look.p95 < 6, bay: film.shots.find((/** @type {any} */ s) => all[i].t < (s.t1 ?? s.u1 * D))?.bay });
    if (o.flash && all[i].mark === 2) { const a = looks[i - 1].luma; let n = 0; for (let k = 0; k < a.length; k++) if (Math.abs(a[k] - look.luma[k]) > 60) n++; const part = n / a.length; all[i].say += ` JUMP ${Math.round(part * 100)}%`; if (part > 0.5) jumps.push(all[i].t); }
    if (film.cfg.plan) { const d = pg.view('depth'); expandFrame(new Uint32Array(d.data.buffer, d.data.byteOffset, d.width * d.height), d.width, d.height, crop, deep, cw, ch); const q = standsOut(film, lib, all[i].t, cell, deep, cw, ch); looks[i].out = q; for (const v of q) all[i].say += ` ${v.id} ${v.apart}`; all[i].say += ` L${look.p95.toFixed(0)}`; }
    if (o.tones) { const q = tonesOf(pg.view('prelut'), { ...img, data: img.data.slice() }, lab); tones.push(q); all[i].say += ` SNAP ${q.off.toFixed(1)} ${q.bad.toFixed(1)}%`; }
    const ox = gap + (i % cols) * (cw + gap), oy = gap + Math.floor(i / cols) * (ch + gap + cap);
    for (let y = 0; y < ch; y++) out.set(cell.subarray(y * cw, (y + 1) * cw), (oy + y) * TW + ox);
    drawText(/** @type {any} */ (img0), ox + 2, oy + ch + 3, all[i].say.toUpperCase().slice(0, 78), [150, 170, 190, 255]);
  }
  // the edit: a block a shot at its real length, light and dark in turn; beats red, closeups and inserts yellow; a tick where a picture above is from
  const put = (/** @type {number} */ x0, /** @type {number} */ x1, /** @type {number} */ y0, /** @type {number} */ y1, /** @type {number} */ c) => { for (let y = y0; y < y1; y++) out.fill(c, y * TW + Math.round(x0), y * TW + Math.max(Math.round(x0) + 1, Math.round(x1))); }, X = (/** @type {number} */ t) => gap + (t / D) * (TW - 2 * gap), Y = TH - line;
  film.shots.forEach((/** @type {any} */ s, /** @type {number} */ i) => put(X(s.t0 ?? s.u0 * D), X(s.t1 ?? s.u1 * D) - 1, Y, Y + 7, s.beat ? 0xff4048c8 : s.bay ? 0xff50a8c8 : i % 2 ? 0xff705848 : 0xffa08870));
  for (const q of all) put(X(q.t), X(q.t) + 1, Y + 7, Y + 11, 0xffffffff);
  if (o.sheet) { fs.mkdirSync(path.dirname(path.resolve(o.sheet)), { recursive: true }); fs.writeFileSync(o.sheet, encodePNG({ width: TW, height: TH, data: img0.data })); }
  await pg.stop();
  { const q = looks.filter((v) => !v.black && !v.bay), mean = (/** @type {string} */ k) => q.reduce((a, v) => a + v[k], 0) / Math.max(1, q.length), night = ['night', 'storm', 'dusk', 'mist'].includes(film.cfg.plan?.grade) || mean('p50') < 45; if (q.length) console.log(`pictures: flat ${mean('flat').toFixed(2)} (0.35 or more)${mean('flat') < 0.35 ? ' LOW' : ''}, hue2 ${mean('hue2').toFixed(2)} (0.95 or more)${mean('hue2') < 0.95 ? ' LOW' : ''}, p50 ${mean('p50').toFixed(0)}, p95 ${mean('p95').toFixed(0)}${night ? ` (over 85 at night)${mean('p95') < 85 ? ' LOW' : ''}` : ''}`); }
  if (o.flash) { const bad = jumps.filter((t, i) => i && t - jumps[i - 1] < 1); console.log(`flash: ${jumps.length} jumps of over 60 luma across half the picture${bad.length ? `; TWICE IN A SECOND at ${bad.map((t) => t.toFixed(1)).join(' ')} s` : ', never two in a second'}`); if (bad.length) process.exitCode = 3; }
  if (o.tones) { const w = tones.reduce((a, b) => (b.bad > a.bad ? b : a)), i = tones.indexOf(w); console.log(`tones: ${(tones.reduce((a, b) => a + b.off, 0) / tones.length).toFixed(2)} off on average, ${(tones.reduce((a, b) => a + b.bad, 0) / tones.length).toFixed(1)} % of the px in a wrong tone, worst ${w.bad.toFixed(1)} % at ${all[i].t.toFixed(1)} s round px ${w.at}`); }
  if (o.read) {
    const normal = looks.map((v, i) => ({ ...v, t: all[i].t, s: film.shots.find((/** @type {any} */ s) => all[i].t < (s.t1 ?? s.u1 * D)) })).filter((v) => !v.black && !v.bay && !DARK.test(v.s?.beat ?? '') && !v.s?.black), before = film.shots.filter((/** @type {any} */ s) => s.beat === 'startle' && s.part === 'hit').map((/** @type {any} */ s) => s.t0);
    const ask = normal.filter((v) => !before.some((/** @type {number} */ T) => v.t < T && v.t > T - 4)), out = Boolean(film.cfg.plan?.places?.every((/** @type {any} */ b) => b.def.outdoor)), both = ask.filter((v) => v.warm > (out ? 0.01 : 0.015) && v.cool > (out ? 0.01 : 0.015)).length / Math.max(1, ask.length), where = (/** @type {any} */ v) => `at ${v.t.toFixed(1)} s (p${v.s?.p ?? '-'} ${v.s?.on ?? ''} ${v.s?.size ?? ''})`;
    { const low = out ? READ.open : READ.p95, dim = ask.filter((v) => v.p95 < low || v.p50 < READ.p50); if (dim.length > ask.length * 0.2) console.log(`     x too dark for a phone: ${dim.length} of ${ask.length} pictures (p95 under ${low} or p50 under ${READ.p50}; episodes 1 and 2: 115 and 40 in the middle): ${dim.slice(0, 5).map((v) => `${where(v).slice(3)} ${v.p95.toFixed(0)} ${v.p50.toFixed(0)}`).join(', ')}`); else for (const v of dim) console.log(`     - dark ${where(v)}: p95 ${v.p95.toFixed(0)}, p50 ${v.p50.toFixed(0)}`); }
    for (const v of ask) for (const q of v.out ?? []) if (q.apart < READ.apart) console.log(`     ${q.named ? 'x' : '-'} ${q.id} does not stand out ${where(v)}: ${q.apart} apart from what is behind it (${READ.apart} or more): another place for it, or a light`);
    for (const v of ask) { const most = READ.cones[/wide|full/.test(v.s?.size ?? 'wide') ? 1 : 0]; if (v.cones > most) console.log(`     x ${v.cones} cones of light in one picture ${where(v)}: ${most} at most (a stage, not a room)`); }
    { const no = ask.filter((v) => v.deep < READ.deep); if (!out && no.length > ask.length * 0.25) console.log(`     x no dark part in ${no.length} of ${ask.length} pictures (${READ.deep * 100} % of the picture under a third of its light; episodes 1 and 2 have it): ${no.slice(0, 5).map((v) => `${where(v).slice(3)} ${Math.round(v.deep * 100)}`).join(', ')}`); }
    // (by day the sky is the one light of a place: said, no fault)
    const byDay = ['day', 'dawn'].includes(/** @type {any} */ (MOODS)[film.cfg.plan?.moodName]?.time);
    if (ask.length > 3 && both < READ.both) console.log(`     ${byDay ? '-' : 'x'} one tone: warm and cool light are both in ${Math.round(both * 100)} % of the pictures (${READ.both * 100} or more)`);
    console.log(`read: ${(film.cfg.plan?.places ?? []).map((/** @type {any} */ b) => `${b.opts.kind} ${b.opts.mood ?? film.cfg.plan.moodName}`).join(' + ')}: ${ask.length} pictures, p95 ${pick(ask.map((v) => v.p95), 0.5).toFixed(0)}, warm and cool in ${Math.round(both * 100)} %, dark part ${Math.round(pick(ask.map((v) => v.deep), 0.5) * 100)} %, cones ${Math.max(0, ...ask.map((v) => v.cones))}, apart ${pick(ask.flatMap((v) => (v.out ?? []).map((/** @type {any} */ q) => q.apart)), 0.5)?.toFixed?.(0) ?? '-'} in the middle`);
  }
  if (o.sheet) console.log(`sheet: ${o.sheet} (${all.length} frames, ${TW}x${TH}, ${((performance.now() - began) / all.length).toFixed(0)} ms each)`);
}

/** What a frame costs on the page's own thread: the ticks it runs and what it draws, without the GPU. The chapter is run for a second in each shot. */
async function cost(/** @type {string} */ page, /** @type {string} */ search) {
  const g = /** @type {any} */ (globalThis), T = { up: 0, draw: 0, on: false }; /** @type {any} */ let film = null;
  const timed = (/** @type {any} */ own, /** @type {'up' | 'draw'} */ k) => (/** @type {any[]} */ ...a) => { const t = performance.now(); own(...a); if (T.on) T[k] += performance.now() - t; };
  installDomShim(`?${search}`);
  g.__filmSink = (/** @type {any} */ q) => { film = q; const own = q.cfg.setupScene; q.cfg.setupScene = (/** @type {any} */ c) => { const h = own(c); return { ...h, update: timed(h.update, 'up'), render: timed(h.render, 'draw') }; }; return true; };
  const { drawPage } = await import('../../pixelcore/scripts/preview.mjs'), born = performance.now(), pg = await drawPage(page, { params: search, timeout: 900 }), D = film.duration, px = pg.px;
  console.log(`  baked and ready in ${((performance.now() - born) / 1000).toFixed(1)} s`);
  const render = px.renderer ?? pg.renderer, said = [];
  let tick = 0, sum = 0, n = 0, worst = 0;
  for (let i = 0; i < film.shots.length; i++) {
    const s = film.shots[i], a = Math.ceil((s.t0 ?? s.u0 * D) * 60) + 2, b = Math.min(Math.floor((s.t1 ?? s.u1 * D) * 60) - 1, a + 60);
    px.step(Math.max(0, a - tick)); tick = Math.max(tick, a);
    let up = 0, dr = 0, k = 0, top = 0;
    for (; tick + 2 <= b; k++) { T.up = T.draw = 0; T.on = true; const q = k % 2 ? 3 : 2; px.step(q); tick += q; render.__draw?.() ?? pg.draw(); T.on = false; up += T.up; dr += T.draw; top = Math.max(top, T.up + T.draw); if (k >= 11) break; }
    if (!k && ++k) continue;
    sum += up + dr; n += k; worst = Math.max(worst, top);
    said.push([i + 1, s.type, s.on ?? '', s.size ?? '', (up / k).toFixed(1), (dr / k).toFixed(1), top.toFixed(1)]);
  }
  for (const q of said) console.log(`  ${String(q[0]).padStart(3)} ${String(q[1]).padEnd(9)}${String(q[2]).padEnd(16)}${String(q[3]).padEnd(8)} ticks ${String(q[4]).padStart(6)} ms  draw ${String(q[5]).padStart(6)} ms  worst ${String(q[6]).padStart(6)} ms`);
  console.log(`cost: ${(sum / n).toFixed(1)} ms a frame on average, ${worst.toFixed(1)} ms at worst, without the GPU (target 25 with it)`);
  await pg.stop();
}

/** The cues of a chapter with those of the things that only know them once they are made (kits of physics.js): made and run for one tick, nothing is drawn @param {any} got */
async function cuesOf(got) {
  const C = got.cfg, plan = C.plan; if (!plan) return [];
  if (!plan.actors.length && !plan.effects.length) return plan.cues;
  const { bakeScene } = await import('../../pixelcore/engine/pixelcore.js'), { makeMysteryEnv } = await import('../../pixelcore/sets/palette.js'), { W, H, worldW, worldH, seed } = plan;
  const env = makeMysteryEnv(C.stack, C.envOverrides), camera = { x: 0, y: 0, interp() {} };
  bakeScene({ seed, view: [W, H], size: [worldW, worldH], layers: C.stack.layers, stages: [{ name: 'world', paint: (/** @type {any} */ c) => C.paintWorld(c, { stack: C.stack, env, seed, W, H, worldW, worldH }) }] });
  const hooks = C.setupScene({ app: null, stack: C.stack, env, camera, seed, duration: plan.duration, W, H, worldW, worldH });
  hooks.reset(); hooks.update(1 / 60, 1 / 60, (await import('../../pixelcore/sets/film.js')).evalShot(plan.shots, 1 / 60, plan.duration, W, H, worldW, worldH, seed));
  return plan.cues;
}

async function main() {
  const o = args(process.argv.slice(2)), dir = path.resolve(fs.existsSync(path.resolve(o.dir)) ? '.' : ROOT, o.dir), film = fs.existsSync(path.join(dir, 'lab.js')) ? (installDomShim('?'), (await import(pathToFileURL(path.join(dir, 'lab.js')).href)).FILM) : JSON.parse(fs.readFileSync(path.join(dir, 'film.json'), 'utf8'));
  const cached = o.timing || path.join(cacheDir(path.basename(dir)), 'timing.json'), given = Boolean(o.timing);
  o.timing = cached && fs.existsSync(cached) ? JSON.parse(fs.readFileSync(cached, 'utf8')) : null; o.text = textOf(dir);
  // (found by itself: only when it is the narration of this very script)
  if (o.timing && !given && !(o.text && o.timing.script === createHash('sha1').update(o.text.map((/** @type {string} */ p) => p.replace(/\n/g, ' ')).join('\n')).digest('hex') && String(film.chapters.map((/** @type {any} */ c) => c.paras)) === String(o.timing.chapters.map((/** @type {any} */ c) => c.paras)))) o.timing = null;
  o.words = o.text?.map((/** @type {string} */ p) => p.split(/\s+/).length) ?? null;
  const lib = { .../** @type {any} */ (await import('../../pixelcore/sets/film.js')), .../** @type {any} */ (await import('../../pixelcore/sets/director.js')) };
  const list = film.chapters.map((/** @type {any} */ c, /** @type {number} */ i) => ({ c, n: i + 1 })).filter((/** @type {any} */ q) => o.chapter === null || q.n === o.chapter || (typeof o.chapter === 'string' && (q.c.id === o.chapter || q.c.id.startsWith(o.chapter))));
  if (!list.length) throw new Error(`no chapter ${o.chapter}: there are ${film.chapters.map((/** @type {any} */ c) => c.id).join(' ')}`);
  let bad = 0; const heard = /** @type {any[]} */ ([]);
  const page = path.join(dir, 'scene.js');
  let passed = 0; const tellers = /** @type {number[]} */ ([]), blows = /** @type {any[]} */ ([]), lengths = /** @type {number[]} */ ([]); let motif = /** @type {any} */ (null), motifs = 0; const moods = /** @type {string[]} */ ([]);
  for (const { c, n } of list) {
    const k = clockOf(c, o); if (k.words) k.extra = k.extra.replace(/(^|&)says=[^&]*/, ''); k.extra = k.extra.replace(/(^|&)names=[^&]*/, ''); let search = `mute=1&paused=1&duration=${k.seconds}&${k.extra}`, told = /** @type {any} */ (null); const warn = console.warn, said = /** @type {string[]} */ ([]);
    let got, r;
    console.warn = (/** @type {any[]} */ ...a) => said.push(a.join(' ').replace('[episode] ', ''));
    try {
      got = await planOf(page, search);
      // (the blows as the finished film gives them, also before there is a narration: what a film times by &hits= is checked where it will be)
      if (got.cfg.plan && !/(^|&)hits=/.test(search)) { const P = got.cfg.plan, hits = (P.C.rows ?? []).filter((/** @type {any} */ v) => v.beat === 'startle' || v.beat === 'reveal').map((/** @type {any} */ v) => ({ p: Math.floor(v.p), t: P.clock.at(v.p, v.f ?? 0) })).sort((/** @type {any} */ a, /** @type {any} */ b) => a.t - b.t).map((/** @type {any} */ v) => `${v.p}:${v.t.toFixed(3)}`).join(','); if (hits) { search += `&hits=${hits}`; said.length = 0; got = await planOf(page, search); } }
      { const P = got.cfg.plan, W = P && (k.words ?? (o.text ? Array.from({ length: P.clock.last - P.clock.first + 1 }, (_, i) => spreadWords(o.text[P.clock.first + i - 1] ?? '', P.clock.at(P.clock.first + i), P.clock.at(P.clock.first + i + 1))) : null)), names = W ? namesOf(P.C, W) : ''; if (names) { search += `&names=${names}`; said.length = 0; got = await planOf(page, search); } }
      const P = got.cfg.plan, late = P?.C.says?.length && o.text ? timesOf(P, o.text, /(^|&)says=/.test(k.extra), k.words) : null;
      if (late && late.says && !/(^|&)says=/.test(search)) { search += `&says=${late.says}`; said.length = 0; got = await planOf(page, search); }
      r = judge(got, lib); if (late) r.errors.push(...late.errors);
      if (got.cfg.plan) { const q = toldIs(got, lib, ACTIONS); r.errors.push(...q.errors); r.notes.push(...q.notes); }
      if (got.cfg.plan && o.text) { told = paragraphs(got, o.text); r.notes.push(...told.notes); }
    } catch (e) { r = { errors: [/** @type {Error} */ (e).message], notes: [] }; if (process.env.DEBUG) console.error(e); } finally { console.warn = warn; }
    bad += r.errors.length;
    const len = (got?.shots ?? []).map((/** @type {any} */ s) => (s.t1 ?? s.u1 * k.seconds) - (s.t0 ?? s.u0 * k.seconds));
    console.log(`${r.errors.length ? 'FAIL' : 'ok  '} ${n} ${c.id}: ${k.seconds.toFixed(0)} s (${k.from}), ${len.length} shots${len.length ? `, ${(len.reduce((/** @type {number} */ a, /** @type {number} */ b) => a + b, 0) / len.length).toFixed(1)} s on average, median ${pick(len, 0.5).toFixed(1)}, 90 % ${pick(len, 0.9).toFixed(1)}, longest ${Math.max(...len).toFixed(1)} s` : ''}`);
    if (got?.cfg.plan) for (const s of got.shots) if (s.beat === 'narrator') tellers.push(passed + s.t0);
    if (got?.cfg.plan) { const P = got.cfg.plan; lengths.push(...len); moods.push(P.moodName); motif ??= P.EP.motif ?? null; motifs += got.shots.filter((/** @type {any} */ s) => s.on === P.EP.motif).length; for (const b of P.cues.filter((/** @type {any} */ q) => q.kind === 'hit' && q.beat === 'startle')) blows.push({ t: passed + b.t, strength: Math.round(b.k * 3), shape: b.shape, on: b.who, id: c.id }); }
    passed += k.seconds;
    if (o.shots && got) console.log(table(got.shots, k.seconds));
    if (told) for (const e of told.lines) console.log(e);
    for (const e of r.errors) console.log(`     x ${e}`);
    /** the sentence that is spoken then @param {number} t */
    const spoken = (t) => { const all = (k.words ?? []).flat(); let i = all.findIndex((/** @type {any} */ w) => w[2] > t); if (i < 0) return ''; const ends = (/** @type {any} */ w) => /[.!?]["'\u201d\u2019]?$/.test(w[0]); let a = i, b = i; while (a > 0 && !ends(all[a - 1])) a--; while (b < all.length - 1 && !ends(all[b])) b++; return all.slice(a, b + 1).map((/** @type {any} */ w) => w[0]).join(' '); };
    for (const e of [...said, ...r.notes]) { const t = /its later part at ([\d.]+) s/.exec(e), s = t ? spoken(Number(t[1]) + 0.8) : ''; console.log(`     - ${e}${s ? `. Said then: "${s}"` : ''}`); }
    if (o.cues && got) heard.push({ chapter: n, id: c.id, seconds: k.seconds, cues: (await cuesOf(got)).map((/** @type {any} */ q) => ({ ...q, ...(q.k === undefined ? {} : { k: Math.round(q.k * 100) / 100 }) })) });
    if (o.cost && got) execFileSync(process.execPath, [fileURLToPath(import.meta.url), '--time', page, search], { stdio: 'inherit' });
    if (o.read && got && !r.errors.some((/** @type {string} */ e) => /^Identifier|is not defined/.test(e))) { let out = ''; try { out = execFileSync(process.execPath, [fileURLToPath(import.meta.url), '--draw', page, search, JSON.stringify({ sheet: o.sheet && (list.length > 1 ? o.sheet.replace(/(\.\w+)$/, `_${n}$1`) : o.sheet), cols: o.cols, read: true })], { encoding: 'utf8', maxBuffer: 1 << 26 }); } catch (e) { out = `     x could not be drawn: ${String(/** @type {any} */ (e).stderr || e).trim().split('\n')[0]}\n`; } const lines = out.split('\n').filter((v) => /^( {5}[x-] |read:|sheet:)/.test(v)); bad += lines.filter((v) => v.startsWith('     x')).length; for (const v of lines) console.log(v); }
    else if (o.sheet && got) await new Promise((res, rej) => { try { execFileSync(process.execPath, [fileURLToPath(import.meta.url), '--draw', page, search, JSON.stringify({ sheet: list.length > 1 ? o.sheet.replace(/(\.\w+)$/, `_${n}$1`) : o.sheet, cols: o.cols, at: o.at, cuts: o.cuts, flash: o.flash, tones: o.tones })], { stdio: 'inherit' }); res(null); } catch (e) { rej(e); } });
  }
  if (o.chapter === null && !fs.existsSync(path.join(dir, 'lab.js'))) {
    const q = rhythm(blows, passed); tellers.forEach((t, i) => { const d = t - (tellers[i - 1] ?? -1e9); if (d > 13 && d < 480) q.errors.push(`who tells it is shown twice within ${(d / 60).toFixed(1)} minutes: once in 8 to 10`); });
    if (list.length > 1 && lengths.length) console.log(`the whole: ${(passed / 60).toFixed(1)} min, ${lengths.length} shots, median ${pick(lengths, 0.5).toFixed(1)} s, 90 % ${pick(lengths, 0.9).toFixed(1)} s, ${blows.length} blows`);
    q.notes.push(...moodNotes(moods)); if (moods.length > 1) console.log(`moods: ${moods.join(' ')}`);
    if (motif && motifs < 3) q.notes.push(`the motif "${motif}" is shown ${motifs} times: at the beginning, near the middle, at the end`);
    bad += q.errors.length; for (const e of q.errors) console.log(`     x ${e}`); for (const e of q.notes) console.log(`     - ${e}`);
  }
  if (o.cues && o.cues !== '-') fs.writeFileSync(o.cues, `${JSON.stringify({ chapters: heard }, null, 1)}\n`);
  else for (const q of heard) for (const c of q.cues) console.log(`  ${q.id} ${c.t.toFixed(2).padStart(7)} ${c.kind.padEnd(10)} ${Object.entries(c).filter(([key, v]) => !['t', 'kind'].includes(key) && v !== undefined).map(([key, v]) => `${key}=${v}`).join(' ')}`);
  console.log(bad ? `film_check: ${bad} errors` : 'film_check: OK');
  process.exitCode = bad ? 1 : 0;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const i = process.argv.indexOf('--draw'), j = process.argv.indexOf('--time');
  const run = j > 0 ? cost(process.argv[j + 1], process.argv[j + 2]).then(() => process.exit(0)) : i > 0 ? (async () => { const [page, search, o] = process.argv.slice(i + 1); await sheet(page, search, await planOf(page, search), JSON.parse(o)); process.exit(process.exitCode ?? 0); })() : main();
  run.catch((e) => { console.error(`film_check: ${process.env.DEBUG ? e.stack : e.message}`); process.exit(2); });
}
