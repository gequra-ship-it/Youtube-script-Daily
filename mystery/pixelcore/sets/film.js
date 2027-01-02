// @ts-check
// The film harness: a timeline of shots over one baked world. Shots are compiled from narration-tied rows (director.js) or written by hand.
//   - whole-px camera; zoom in quarters, only ever changed by a cut (window.__shotZoom { zoom, focusX, focusY } is the crop the capture takes)
//   - cfg.setupScene(ctx) -> { reset, update(dt, t, shot), render(r, t, shot), onBaked?({ renderer, baked, layer }), registerRamps?, inspect?, boxes? }
//   - cfg.stack (your planes), cfg.fittedPalette (colours), cfg.buildPalette({ baked, env, stack, name }) -> colours, cfg.cameraKeys (the first sample)
// One clock: camera, people and light of a frame read the time of the last tick, so nothing shivers against anything else.

import {
  createApp, bakeScene, setFrame, setStyle, STEP, createPathCamera, registerPalette,
} from '../engine/pixelcore.js';
import { makeMysteryStack, makeMysteryEnv, registerMysteryPalette } from './palette.js';

export function resolveCameraKeys(keys, duration) {
  if (!keys || !keys.length) return [{ t: 0, x: 0, y: 0 }, { t: duration, x: 0, y: 0 }];
  if (typeof keys[0].u === 'number') return keys.map((k) => ({ ...k, t: Number(k.u) * duration }));
  const scale = duration / Math.max(0.001, keys[keys.length - 1].t ?? duration);
  return keys.map((k) => ({ ...k, t: (k.t ?? 0) * scale }));
}

function easeInOut(u) {
  const c = Math.max(0, Math.min(1, u));
  return c < 0.5 ? 2 * c * c : 1 - Math.pow(-2 * c + 2, 2) / 2;
}

/** 12 % ease in, 76 % cruise, 12 % ease out (hand-written shots) */
function smoothMove(u) {
  const c = Math.max(0, Math.min(1, u)), r = 0.12, k = 1 / (1 - r);
  if (c < r) return 0.5 * k * (c * c) / r;
  if (c > 1 - r) return 1 - 0.5 * k * ((1 - c) * (1 - c)) / r;
  return k * (c - 0.5 * r);
}

// ---- whole-px camera arithmetic ------------------------------------------------------------------------------
// What moves is counted in film frames (24 a second), never in seconds: a move is `k` px every `hold` frames, so its cadence is
// even in the capture (which shows ticks round(2.5 n)) and the same after a seek.

export const FPS = 24;
/** frames of film since a moment; the quarter takes up that the capture's ticks fall up to half a tick beside a frame */
export const frameOf = (t) => Math.floor(t * FPS + 0.25);

/** The steady way to cover at most `dist` px in `sec` s without ever standing still: { dir, hold, k, total }. */
export function evenMove(dist, sec) {
  const n = Math.abs(Math.round(dist)), frames = Math.max(1, Math.round(sec * FPS)), dir = dist < 0 ? -1 : 1;
  if (!n) return { dir, hold: 1, k: 0, total: 0 };
  const k = Math.max(1, Math.floor(n / frames)), hold = n >= frames ? 1 : Math.ceil(frames / n);
  return { dir, hold, k, total: k * Math.floor((frames - 1) / hold) };
}
/** px gone at frame `f` of a move, never past its end */
export const moveAt = (m, f) => (m ? m.dir * Math.min(m.total, m.k * Math.floor(Math.max(0, f) / m.hold)) : 0);

/** the breath of the hand that holds the camera: -1, 0 or 1 px, one value for 0.75 s */
export function handheld(t, seed = 1) {
  let x = Math.imul(Math.floor(t / 0.75 + 1e-6) ^ Math.imul(seed, 7919), 0x9E3779B1);
  x ^= x >>> 15; x = Math.imul(x, 0x85EBCA6B);
  return [0, 0, 1, 0, 0, -1][Math.floor((((x ^ (x >>> 13)) >>> 0) / 4294967296) * 6)];
}

/** zooms are quarters: at 1080p every art px is then the same whole number of screen px (4 at zoom 1, 16 at zoom 4: a closeup) */
export const snapZoom = (z) => Math.max(1, Math.min(4, Math.round(z * 4) / 4));

/** A blow to the camera: whole px, one place a film frame, hardest at once and gone after `frames`. @param {number} f @param {{ amp: number, frames: number }} o @param {number} [seed] @returns {[number, number]} */
export function shakeAt(f, o, seed = 1) {
  if (f < 0 || f >= o.frames) return [0, 0];
  const e = o.amp * (1 - f / o.frames) ** 2, h = Math.imul((f + 1) ^ Math.imul(seed, 31), 0x9E3779B1) >>> 0, flip = f % 2 ? -1 : 1;
  return [Math.round(e * flip * (0.75 + 0.25 * ((h >>> 8) & 1))), Math.round(e * 0.7 * ((h >>> 16) & 1 ? 1 : -1))];
}

const STILL = new Set(['hold', 'pov', 'horror', 'insert']);
/** half of a cut's dark dip, s: of a hand-written cut that jumps, of a cut between two places, of one to another time (VISUAL.md C9: 8 to 12 frames, 24 to 48) */
export const DIP = 0.09, DIP_PLACE = 0.19, DIP_ACT = 0.75;

/** does the picture go on from shot a to shot b without a jump of the camera? */
function continues(a, b) {
  if (!a || !b) return false;
  const same = (p, q) => Math.abs((p ?? 0) - (q ?? 0)) < 1;
  if (STILL.has(a.type) && STILL.has(b.type)) return same(a.x0, b.x0) && same(a.y0, b.y0);
  if (a.type === 'follow' && b.type === 'follow') return same(a.actorX1 ?? -9999, b.actorX0 ?? 9999);
  if (a.type === 'vertical' && b.type === 'vertical') return same(a.y1 ?? -9999, b.y0 ?? 9999) && same(a.x1 ?? a.x0, b.x0);
  return false;
}
/** half the dark dip between two neighbours, s; 0: none. A compiled shot says so (cut: 'dip'); a hand-written one dips where the camera jumps. */
const dips = (a, b) => (!a || !b ? 0 : b.v === 2 ? (b.cut === 'dip' ? DIP_PLACE : b.cut === 'act' ? DIP_ACT : 0) : continues(a, b) ? 0 : DIP);

/**
 * The film at time `t` (0..duration). Shots come from director.js (v: 2, seconds t0..t1, moves worked out) or are written by hand:
 * { u0, u1, type, x0, y0, actorX0, actorX1, speed, zoom, focusX, focusY } (the first two episodes).
 *   hold pov horror insert            the camera stands · push: it stands and cuts closer along its axis (shot.ladder), the light closes in (iris)
 *   drift truck reveal pan vertical   the camera moves in whole px at an even pace · hand: it stands and breathes 1 px
 *   follow                            somebody walks for as long as the shot lasts, at one place of the frame to the px
 *   whip                              nine frames across to where it stands, the rows drawn out (shot.whip)
 *   rack                              it stands; the eye goes from the foreground to the play plane
 */
export function evalShot(shots, t, duration, W, H, worldW, worldH, seed = 1) {
  const startOf = (s) => s.t0 ?? s.u0 * duration, endOf = (s) => s.t1 ?? s.u1 * duration;
  const now = Math.max(0, Math.min(duration, t));
  let idx = shots.length - 1;
  for (let i = 0; i < shots.length; i++) if (now + 1e-4 < endOf(shots[i])) { idx = i; break; }
  const s = shots[idx], prev = shots[idx - 1] ?? null, next = shots[idx + 1] ?? null;
  const t0 = startOf(s), shotDur = Math.max(1e-4, endOf(s) - t0);
  const localT = Math.max(0, Math.min(shotDur, now - t0)), localU = localT / shotDur, f = frameOf(localT);
  const sameAsPrev = continues(prev, s), sameAsNext = continues(s, next);

  let cutFade = 0;
  const dipIn = Math.min(dips(prev, s), shotDur / 2), dipOut = Math.min(dips(s, next), shotDur / 2);
  if (localT < dipIn) cutFade = 1 - localT / dipIn; else if (shotDur - localT < dipOut) cutFade = 1 - (shotDur - localT) / dipOut;
  if (s.black) cutFade = 1;

  const cx = (x) => Math.max(s.minX ?? 0, Math.min(s.maxX ?? worldW - W, Math.round(x))), cy = (y) => Math.max(0, Math.min(worldH - H, Math.round(y)));
  const dir = s.dir ?? ((s.actorX1 ?? 0) < (s.actorX0 ?? 0) ? -1 : 1);
  let camX = cx(s.x0 ?? 0), camY = cy(s.y0 ?? 0), actorX = s.actorX0 ?? null, walking = false, walkD = 0, walkTotal = 0;
  let zoom = snapZoom(s.zoom ?? 1), focusX = s.focusX ?? 0.5, focusY = s.focusY ?? 0.55, iris = 1, lamp = 1, rack = null;

  if (s.v === 2) {
    if (s.type === 'follow') {
      walkTotal = s.walk.total; walkD = Math.abs(moveAt(s.walk, f)); walking = walkTotal > 0;
      actorX = s.actorX0 + moveAt(s.walk, f);
      camX = cx(actorX - s.lead);
    } else if (s.move) { if (s.type === 'vertical') camY = cy(s.y0 + moveAt(s.move, f)); else camX = cx(s.x0 + moveAt(s.move, f)); }
    if (s.type === 'hand') {
      const h = handheld(localT, seed + idx);
      if (worldH > H) camY = cy(camY + h); else camX = cx(camX + h);
    }
    if (s.ladder) {
      const q = s.ladder[s.ladderAt ? s.ladderAt.filter((/** @type {number} */ u) => localU >= u).length : Math.min(s.ladder.length - 1, Math.floor(localU * s.ladder.length))];
      zoom = q.zoom; focusX = q.focusX; focusY = q.focusY;
      if (s.type === 'push') iris = 1 - 0.05 * Math.round(9 * easeInOut(localU));
    }
    if (s.light) lamp = [0.35, 0.55, 0.8, 1][Math.min(3, Math.floor(localT / 0.7))];
    if (s.dim) lamp = s.dim[Math.min(s.dim.length - 1, Math.floor(localU * s.dim.length))];
    if (s.crash) ({ zoom, focusX, focusY } = s.crash[Math.min(s.crash.length - 1, Math.floor(f / (s.crashF ?? 2)))]);                 // (steps along the axis, some frames each)
    if (s.shake) {
      const [sx, sy] = shakeAt(f, s.shake, seed + idx), m = s.shake.amp, hw = 0.5 / zoom, hh = 0.5 / zoom;
      focusX = Math.max(hw + m / W, Math.min(1 - hw - m / W, focusX)) + sx / W; focusY = Math.max(hh + m / H, Math.min(1 - hh - m / H, focusY)) + sy / H;
    }
    if (s.type === 'rack') rack = localU < 0.45 ? s.from ?? 'fore' : s.to ?? 'play';
  } else if (s.type === 'follow') {
    const ax0 = s.actorX0 ?? 120, ax1 = s.actorX1 ?? ax0, walkDist = Math.abs(ax1 - ax0), startPad = sameAsPrev ? 0 : Math.min(1, shotDur * 0.04);
    const avail = Math.max(1, shotDur - startPad - (sameAsNext ? 0 : Math.min(1.5, shotDur * 0.06)));
    const walkDur = Math.min(avail, Math.max(4, walkDist / Math.max(10, s.speed ?? FPS) / 0.88));       // (0.88: the cruise of smoothMove is that speed)
    walking = walkDist > 4 && localT >= startPad && localT <= startPad + walkDur;
    actorX = walking ? Math.round(ax0 + (ax1 - ax0) * smoothMove((localT - startPad) / walkDur)) : localT < startPad ? ax0 : ax1;
    walkTotal = walkDist; walkD = Math.abs(actorX - ax0);
    camX = cx(actorX - Math.round(dir > 0 ? W * 0.36 : W * 0.64));
  } else if (s.type === 'vertical' || s.type === 'pan') {
    const dx = (s.x1 ?? s.x0 ?? 0) - (s.x0 ?? 0), dy = (s.y1 ?? s.y0 ?? 0) - (s.y0 ?? 0), start = sameAsPrev ? 0 : Math.min(shotDur * 0.06, 1.2);
    const moveSec = Math.min(Math.max(1, shotDur - start), Math.max(4, Math.hypot(dx, dy) / Math.max(8, s.speed ?? FPS)));
    const e = smoothMove((localT - start) / Math.max(0.1, moveSec));
    camX = cx((s.x0 ?? 0) + dx * e); camY = cy((s.y0 ?? 0) + dy * e);
  } else if (s.type === 'horror') {
    if (!s.zoom && !sameAsPrev) zoom = [1, 1.25, 1.5][Math.min(2, Math.floor(localU * 3))];      // dread comes closer by cuts
    focusX = s.focusX ?? 0.64; focusY = s.focusY ?? 0.54;
  } else if (s.type === 'pov') { actorX = null; focusY = s.focusY ?? 0.52; }

  return {
    index: idx, subIdx: 0, shot: s, type: s.type, localU, localT, shotDur, cutFade, camX, camY, actorX, walking, dir, walkD, walkTotal, zoom, focusX, focusY,
    /** a blow that breaks the picture: how many frames into it, or -1 */ tear: s.tear ? Math.max(-1, s.tear - Math.ceil((shotDur - localT) * FPS - 0.25)) : -1,
    /** a whip-pan under way: px a frame, 0 when it stands */ whip: s.type === 'whip' && s.move && Math.abs(moveAt(s.move, f)) < s.move.total ? s.move.dir * s.move.k : 0,
    iris, lamp, rack, tag: s.tag ?? '', p: s.p ?? null, who: s.who ?? null, on: s.on ?? null, beat: s.beat ?? null, part: s.part ?? null, bay: s.bay ?? null, t: now,
    /** seconds since the first shot with that tag began, or -1: an event keyed to this survives any change of the edit @param {string} name */
    since(name) { const q = shots.find((x) => x.tag === name); return q && now + 1e-4 >= startOf(q) ? Math.max(0, now - startOf(q)) : -1; },
  };
}

export async function createMysteryFilm(cfg) {
  const params = new URLSearchParams(globalThis.location?.search ?? '');
  const W = cfg.width ?? 480, H = cfg.height ?? 270;
  const worldW = cfg.worldW ?? W * 3, worldH = cfg.worldH ?? H;
  const duration = Number(params.get('duration')) || cfg.duration || 24;
  const seed = Number(params.get('seed')) || cfg.seed || 7114;

  // a checker in Node asks for the plan, not for the pictures (tools/check/film_check.mjs)
  const sink = /** @type {any} */ (globalThis).__filmSink;
  if (sink && !sink({ cfg, W, H, worldW, worldH, duration, seed, shots: cfg.shots ?? null })) return null;       // (true: go on with cfg as the checker left it)

  setFrame(W, H);
  setStyle({ seed });

  const stack = cfg.stack ?? makeMysteryStack();
  const env = makeMysteryEnv(stack, cfg.envOverrides ?? {});
  const paletteName = env.palette ?? 'mystery';
  registerMysteryPalette(env, paletteName, cfg.extraRamps ?? []);
  if (cfg.fittedPalette) registerPalette(paletteName, cfg.fittedPalette);

  const hasShots = Array.isArray(cfg.shots) && cfg.shots.length > 0;
  const resolvedKeys = hasShots ? null : resolveCameraKeys(cfg.cameraKeys, duration);

  const sceneFactory = (app) => {
    const path = resolvedKeys ? createPathCamera(resolvedKeys) : null;
    let simT = 0;
    /** the time a frame shows: that of the last tick, unless it lies somewhere else altogether (a seek that has not run yet) */
    const clock = (t) => {
      const c = Math.min(Math.max(t, 0), duration);
      return Math.abs(c - simT) <= 2 * STEP ? Math.min(simT, duration) : c;
    };
    const getShot = (t) => (hasShots ? evalShot(cfg.shots, t, duration, W, H, worldW, worldH, seed) : null);
    const zoomOf = (st) => { /** @type {any} */ (globalThis).__shotZoom = { zoom: st?.zoom ?? 1, focusX: st?.focusX ?? 0.5, focusY: st?.focusY ?? 0.5 }; };

    const first = getShot(0);
    zoomOf(first);
    const camera = {
      x: first ? first.camX : resolvedKeys[0].x,
      y: first ? first.camY : resolvedKeys[0].y,
      interp(alpha, out) {
        const t = app.timeOverride ?? (app.loop.frame + alpha) * STEP + app.timeOffset;
        if (hasShots) {
          const st = getShot(clock(t));
          out.x = camera.x = st.camX;
          out.y = camera.y = st.camY;
          zoomOf(st);
        } else {
          path.at(Math.min(Math.max(t, 0), duration));
          out.x = camera.x = path.x;
          out.y = camera.y = path.y;
        }
      },
    };

    const hooks = cfg.setupScene({
      app, stack, env, duration, seed, W, H, worldW, worldH, camera, getShot,
    });

    const stepSim = (dt) => {
      if (dt > 0) simT += dt;
      const st = getShot(simT);
      if (st) { camera.x = st.camX; camera.y = st.camY; zoomOf(st); }       // (kits are culled by where the camera is, also in a seek)
      hooks.update(dt, simT, st);
    };

    return {
      camera,
      enter() {
        const baked = bakeScene({
          seed,
          view: [W, H],
          size: [worldW, worldH],
          layers: stack.layers,
          stages: [{ name: 'world', paint: (ctx) => cfg.paintWorld(ctx, { stack, env, seed, W, H, worldW, worldH }) }],
        });
        const colors = cfg.fittedPalette ?? cfg.buildPalette?.({ baked, env, stack, name: paletteName });
        if (colors) registerPalette(paletteName, colors);
        else if (hooks.registerRamps) registerMysteryPalette(env, paletteName, cfg.extraRamps ?? [], { exact: Object.values(hooks.registerRamps) });   // (a registered ramp is held to the step)
        if (hooks.registerRamps) app.renderer.registerRamps(hooks.registerRamps);
        app.renderer.setEnvironment(env);
        app.renderer.preloadPalette(paletteName);
        app.setLayers(baked.layers);
        // what needs the painted px: fracture, matter, slant water, emitter switches, the env of a lightning
        hooks.onBaked?.({ renderer: app.renderer, baked, layer: (n) => baked.layers.find((l) => l.name === n) });
        stepSim(0);
      },
      update(dt) { stepSim(dt); },
      time(t) {
        hooks.reset();
        simT = 0;
        const ticks = Math.round(Math.min(Math.max(t, 0), duration) / STEP);
        for (let i = 0; i < ticks; i++) stepSim(STEP);
        stepSim(0);
      },
      render(r) {
        const t = clock(r.time), st = getShot(t);
        if (st) zoomOf(st);
        hooks.render(r, t, st);
      },
      inspect: () => ({ duration, world: [worldW, worldH], view: [W, H], ...(hooks.inspect ? hooks.inspect() : {}) }),
      boxes: () => (hooks.boxes ? hooks.boxes() : []),
    };
  };

  const app = await createApp({
    canvas: /** @type {HTMLCanvasElement} */ (document.getElementById('view')),
    width: W,
    height: H,
    seed,
    rendererOptions: { depth: stack.depth },
    scenes: { main: sceneFactory },
    initial: 'main',
  });

  /** @type {any} */ (globalThis).__demo = { app, duration, worldW, worldH, W, H, shots: cfg.shots ?? null, plan: cfg.plan ?? null };
  app.start();
  return app;
}
