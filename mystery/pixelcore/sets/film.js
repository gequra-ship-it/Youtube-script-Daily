// @ts-check
// Unified cinema-shot film harness for Miya's Exit Interview (Plan B — Local GPU Pixelcore).
// Supports:
//   - Multi-shot cinematic editing (`shots: [...]`) with dynamic ~20s sub-cut rhythm & crisp integer zoom (1x / 1.5x / 2x):
//       * 'hold' / 'pov' / 'horror' : locked camera (0px judder), automatic sub-cut framing (wide -> medium 1.5x -> tight 2x)
//       * 'follow'                  : continuous multi-waypoint protagonist walk/explore/pause/lookback at smooth >=24 px/s
//       * 'pan' / 'vertical'        : intentional smooth horizontal/vertical camera moves (e.g. shaft descent)
//   - Exposes `window.__px.shotZoom` ({ zoom, focusX, focusY }) for zero-blur nearest-neighbor close-up crops in capture_pixelcore.mjs
//   - Legacy `cameraKeys` compatibility for existing samples (knock-sample)

import {
  createApp, setFrame, setStyle, STEP, createPathCamera,
} from '../engine/pixelcore.js';
import { makeMysteryStack, makeMysteryEnv, registerMysteryPalette } from './palette.js';

export function resolveCameraKeys(keys, duration) {
  if (!keys || !keys.length) return [{ t: 0, x: 0, y: 0 }, { t: duration, x: 0, y: 0 }];
  if (typeof keys[0].u === 'number') {
    return keys.map((k) => ({ ...k, t: Number(k.u) * duration }));
  }
  const origDur = Math.max(0.001, keys[keys.length - 1].t ?? duration);
  const scale = duration / origDur;
  return keys.map((k) => ({ ...k, t: (k.t ?? 0) * scale }));
}

function easeInOut(u) {
  const c = Math.max(0, Math.min(1, u));
  return c < 0.5 ? 2 * c * c : 1 - Math.pow(-2 * c + 2, 2) / 2;
}

function smoothMove(u) {
  const c = Math.max(0, Math.min(1, u));
  // Smooth 12% ease-in / 76% constant cruise / 12% ease-out for natural steady walking
  const r = 0.12;
  const k = 1 / (1 - r);
  if (c < r) return 0.5 * k * (c * c) / r;
  if (c > 1 - r) {
    const d = 1 - c;
    return 1 - 0.5 * k * (d * d) / r;
  }
  return k * (c - 0.5 * r);
}

/**
 * Evaluate a multi-shot cinematic timeline at time `t` (0..duration).
 * - 'follow'         : single uninterrupted smooth walk from actorX0 -> actorX1 at natural speed, steady zoom (no stop-and-go, no zoom popping)
 * - 'pan'/'vertical' : smooth single camera move, steady zoom (or smooth eased zoom if continuing same vertical shaft)
 * - 'hold'/'pov'/'horror' : locked camera (0px judder); smooth eased zoom-in when cutting to a closer zoom on the same framing
 */
export function evalShot(shots, t, duration, W, H, worldW, worldH) {
  const u = duration > 0 ? Math.max(0, Math.min(1, t / duration)) : 0;
  let idx = shots.length - 1;
  for (let i = 0; i < shots.length; i++) {
    if (u < shots[i].u1 || i === shots.length - 1) {
      idx = i;
      break;
    }
  }
  const s = shots[idx];
  const prev = idx > 0 ? shots[idx - 1] : null;
  const next = idx < shots.length - 1 ? shots[idx + 1] : null;
  const span = Math.max(1e-5, s.u1 - s.u0);
  const localU = Math.max(0, Math.min(1, (u - s.u0) / span));
  const shotDur = span * duration;
  const localT = localU * shotDur;

  // Detect seamless continuations (same scene & camera position, only zooming in/out or continuing walk/descent)
  const sameAsPrev = Boolean(prev && prev.type === s.type && (
    (s.type === 'horror' || s.type === 'pov' || s.type === 'hold') && Math.abs((prev.x0 ?? 0) - (s.x0 ?? 0)) <= 40 && Math.abs((prev.y0 ?? 0) - (s.y0 ?? 0)) <= 40
    || (s.type === 'follow' && Math.abs((prev.actorX1 ?? -9999) - (s.actorX0 ?? 9999)) <= 20)
    || (s.type === 'vertical' && Math.abs((prev.y1 ?? -9999) - (s.y0 ?? 9999)) <= 20 && Math.abs((prev.x1 ?? prev.x0 ?? 0) - (s.x0 ?? 0)) <= 20)
  ));
  const sameAsNext = Boolean(next && next.type === s.type && (
    (s.type === 'horror' || s.type === 'pov' || s.type === 'hold') && Math.abs((next.x0 ?? 0) - (s.x0 ?? 0)) <= 40 && Math.abs((next.y0 ?? 0) - (s.y0 ?? 0)) <= 40
    || (s.type === 'follow' && Math.abs((s.actorX1 ?? -9999) - (next.actorX0 ?? 9999)) <= 20)
    || (s.type === 'vertical' && Math.abs((s.y1 ?? -9999) - (next.y0 ?? 9999)) <= 20 && Math.abs((s.x1 ?? s.x0 ?? 0) - (next.x0 ?? 0)) <= 20)
  ));

  // Crisp 0.22s dark fade ONLY on genuine scene/angle cuts (never on seamless continuations or arbitrary sub-timers)
  let cutFade = 0;
  if (idx > 0 && !sameAsPrev && localT < 0.22) cutFade = 1 - localT / 0.22;
  else if (idx < shots.length - 1 && !sameAsNext && shotDur - localT < 0.22) cutFade = 1 - (shotDur - localT) / 0.22;

  let camX = s.x0 ?? 0;
  let camY = s.y0 ?? 0;
  let actorX = s.actorX0 ?? null;
  let walking = false;
  let dir = s.dir ?? ((s.actorX1 ?? 0) < (s.actorX0 ?? 0) ? -1 : 1);
  const targetZoom = s.zoom ?? 1.0;
  let zoom = targetZoom;
  let focusX = s.focusX ?? 0.5;
  let focusY = s.focusY ?? 0.55;

  // Smooth eased zoom transition (2.8s) when continuing from the previous shot with a different zoom
  if (sameAsPrev && prev) {
    const prevZoom = prev.zoom ?? 1.0;
    if (Math.abs(targetZoom - prevZoom) > 0.01) {
      const zDur = Math.min(3.0, Math.max(1.8, shotDur * 0.22));
      const zU = easeInOut(Math.min(1, localT / zDur));
      zoom = prevZoom + (targetZoom - prevZoom) * zU;
      const pfx = prev.focusX ?? focusX;
      const pfy = prev.focusY ?? focusY;
      focusX = pfx + (focusX - pfx) * zU;
      focusY = pfy + (focusY - pfy) * zU;
    }
  }

  if (s.type === 'follow') {
    const ax0 = s.actorX0 ?? 120;
    const ax1 = s.actorX1 ?? ax0;
    const walkDist = Math.abs(ax1 - ax0);
    const targetSpeed = s.speed ?? 22;
    // Single uninterrupted smooth walk (no stop-and-go phases, no zoom popping)
    const startPad = sameAsPrev ? 0 : Math.min(1.0, shotDur * 0.04);
    const endPad = sameAsNext ? 0 : Math.min(1.5, shotDur * 0.06);
    const availDur = Math.max(1.0, shotDur - startPad - endPad);
    // Walk at natural speed; if the shot is longer, hold calmly at destination once arrived
    const walkDur = Math.min(availDur, Math.max(4.0, walkDist / Math.max(10, targetSpeed)));
    if (walkDist > 4 && localT >= startPad && localT <= startPad + walkDur) {
      const wU = (localT - startPad) / walkDur;
      walking = true;
      actorX = ax0 + (ax1 - ax0) * smoothMove(wU);
    } else if (localT < startPad) {
      walking = false;
      actorX = ax0;
    } else {
      walking = false;
      actorX = ax1;
    }
    const leadOffset = dir > 0 ? W * 0.36 : W * 0.64;
    camX = Math.max(0, Math.min(worldW - W, actorX - leadOffset));
    camY = s.y0 ?? 0;
  } else if (s.type === 'vertical' || s.type === 'pan') {
    const dx = (s.x1 ?? s.x0 ?? 0) - (s.x0 ?? 0);
    const dy = (s.y1 ?? s.y0 ?? 0) - (s.y0 ?? 0);
    const dist = Math.hypot(dx, dy);
    const targetSpeed = s.speed ?? 20;
    const moveStart = sameAsPrev ? 0 : Math.min(shotDur * 0.06, 1.2);
    const availDur = Math.max(1.0, shotDur - moveStart);
    const moveSec = Math.min(availDur, Math.max(4.0, dist / Math.max(8, targetSpeed)));
    const mU = Math.max(0, Math.min(1, (localT - moveStart) / Math.max(0.1, moveSec)));
    const e = smoothMove(mU);
    camX = Math.max(0, Math.min(worldW - W, (s.x0 ?? 0) + dx * e));
    camY = Math.max(0, Math.min(worldH - H, (s.y0 ?? 0) + dy * e));
  } else if (s.type === 'horror') {
    camX = Math.max(0, Math.min(worldW - W, s.x0 ?? 0));
    camY = Math.max(0, Math.min(worldH - H, s.y0 ?? 0));
    actorX = s.actorX0 ?? null;
    if (!s.zoom && !sameAsPrev) {
      // Gentle continuous creeping dread zoom if no explicit zoom was provided
      zoom = 1.0 + 0.5 * easeInOut(localU);
    }
    focusX = s.focusX ?? 0.64;
    focusY = s.focusY ?? 0.54;
  } else if (s.type === 'pov') {
    camX = Math.max(0, Math.min(worldW - W, s.x0 ?? 0));
    camY = Math.max(0, Math.min(worldH - H, s.y0 ?? 0));
    actorX = null;
    focusX = s.focusX ?? 0.50;
    focusY = s.focusY ?? 0.52;
  } else {
    // 'hold' establishing: completely rock-solid, no random zoom pops
    camX = Math.max(0, Math.min(worldW - W, s.x0 ?? 0));
    camY = Math.max(0, Math.min(worldH - H, s.y0 ?? 0));
    actorX = s.actorX0 ?? null;
  }

  return {
    index: idx,
    subIdx: 0,
    shot: s,
    type: s.type,
    localU,
    localT,
    shotDur,
    cutFade,
    camX,
    camY,
    actorX,
    walking,
    dir,
    zoom,
    focusX,
    focusY,
  };
}

export async function createMysteryFilm(cfg) {
  const params = new URLSearchParams(globalThis.location?.search ?? '');
  const W = cfg.width ?? 480;
  const H = cfg.height ?? 270;
  const worldW = cfg.worldW ?? W * 3;
  const worldH = cfg.worldH ?? H;
  const duration = Number(params.get('duration')) || cfg.duration || 24;
  const seed = Number(params.get('seed')) || cfg.seed || 7114;

  setFrame(W, H);
  setStyle({ seed });

  const stack = cfg.stack ?? makeMysteryStack();
  const env = makeMysteryEnv(stack, cfg.envOverrides ?? {});
  registerMysteryPalette(env, env.palette ?? 'mystery', cfg.extraRamps ?? []);

  const hasShots = Array.isArray(cfg.shots) && cfg.shots.length > 0;
  const resolvedKeys = hasShots ? null : resolveCameraKeys(cfg.cameraKeys, duration);

  const sceneFactory = (app) => {
    const path = resolvedKeys ? createPathCamera(resolvedKeys) : null;
    let simT = 0;

    const getShot = (t) => (hasShots ? evalShot(cfg.shots, t, duration, W, H, worldW, worldH) : null);

    const initCam = hasShots
      ? evalShot(cfg.shots, 0, duration, W, H, worldW, worldH)
      : { camX: resolvedKeys[0].x, camY: resolvedKeys[0].y, zoom: 1, focusX: 0.5, focusY: 0.5 };

    /** @type {any} */ (globalThis).__shotZoom = { zoom: initCam.zoom ?? 1, focusX: initCam.focusX ?? 0.5, focusY: initCam.focusY ?? 0.5 };

    const camera = {
      x: initCam.camX,
      y: initCam.camY,
      interp(alpha, out) {
        const t = app.timeOverride ?? (app.loop.frame + alpha) * STEP + app.timeOffset;
        const clamped = Math.min(Math.max(t, 0), duration);
        if (hasShots) {
          const st = getShot(clamped);
          out.x = st.camX;
          out.y = st.camY;
          camera.x = st.camX;
          camera.y = st.camY;
          /** @type {any} */ (globalThis).__shotZoom = { zoom: st.zoom, focusX: st.focusX, focusY: st.focusY };
        } else {
          path.at(clamped);
          out.x = path.x;
          out.y = path.y;
          camera.x = path.x;
          camera.y = path.y;
        }
      },
    };

    const hooks = cfg.setupScene({
      app, stack, env, duration, seed, W, H, worldW, worldH, camera, getShot,
    });

    const stepSim = (dt) => {
      if (dt > 0) simT += dt;
      const st = getShot(simT);
      if (st) /** @type {any} */ (globalThis).__shotZoom = { zoom: st.zoom, focusX: st.focusX, focusY: st.focusY };
      hooks.update(dt, simT, st);
    };

    return {
      camera,
      enter() {
        const baked = app.bakeScene
          ? app.bakeScene({
              seed,
              view: [W, H],
              size: [worldW, worldH],
              layers: stack.layers,
              stages: [{ name: 'world', paint: (ctx) => cfg.paintWorld(ctx, { stack, env, seed, W, H, worldW, worldH }) }],
            })
          : null;
        if (baked) {
          if (hooks.registerRamps) app.renderer.registerRamps(hooks.registerRamps);
          app.renderer.setEnvironment(env);
          app.renderer.preloadPalette(env.palette ?? 'mystery');
          app.setLayers(baked.layers);
        }
        stepSim(0);
      },
      update(dt) {
        stepSim(dt);
      },
      time(t) {
        hooks.reset();
        simT = 0;
        const clamped = Math.min(Math.max(t, 0), duration);
        const ticks = Math.round(clamped / STEP);
        for (let i = 0; i < ticks; i++) stepSim(STEP);
        stepSim(0);
      },
      render(r) {
        const t = Math.min(Math.max(r.time, 0), duration);
        const st = getShot(t);
        if (st) /** @type {any} */ (globalThis).__shotZoom = { zoom: st.zoom, focusX: st.focusX, focusY: st.focusY };
        hooks.render(r, t, st);
      },
      inspect: () => ({
        duration,
        world: [worldW, worldH],
        view: [W, H],
        ...(hooks.inspect ? hooks.inspect() : {}),
      }),
      boxes: () => (hooks.boxes ? hooks.boxes() : []),
    };
  };

  const { bakeScene } = await import('../engine/pixelcore.js');
  const app = await createApp({
    canvas: /** @type {HTMLCanvasElement} */ (document.getElementById('view')),
    width: W,
    height: H,
    seed,
    rendererOptions: { depth: stack.depth },
    scenes: {
      main: (a) => {
        a.bakeScene = bakeScene;
        return sceneFactory(a);
      },
    },
    initial: 'main',
  });

  /** @type {any} */ (globalThis).__demo = { app, duration, worldW, worldH, W, H };
  app.start();
  return app;
}
