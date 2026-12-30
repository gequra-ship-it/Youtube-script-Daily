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

/**
 * Evaluate a multi-shot cinematic timeline at time `t` (0..duration).
 * Automatically injects dynamic ~20s sub-cut framing (wide 1x -> medium 1.5x -> tight 2x close-up)
 * on long shots so no shot ever feels static, while keeping zero pixel-snap judder.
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
  const span = Math.max(1e-5, s.u1 - s.u0);
  const localU = Math.max(0, Math.min(1, (u - s.u0) / span));
  const shotDur = span * duration;
  const localT = localU * shotDur;

  // Dynamic ~20s sub-beat index inside long shots for varied close-up/wide cutting rhythm
  const subLen = 20;
  const subCount = Math.max(1, Math.round(shotDur / subLen));
  const subDur = shotDur / subCount;
  const subIdx = Math.min(subCount - 1, Math.floor(localT / Math.max(0.1, subDur)));
  const subT = localT - subIdx * subDur;

  // Crisp 0.18s dark transition on main shot cuts (and ultra-brief 0.10s blink on sub-cuts)
  let cutFade = 0;
  if (idx > 0 && localT < 0.18) cutFade = 1 - localT / 0.18;
  else if (idx < shots.length - 1 && shotDur - localT < 0.18) cutFade = 1 - (shotDur - localT) / 0.18;
  else if (subCount > 1 && subIdx > 0 && subT < 0.10) cutFade = (1 - subT / 0.10) * 0.65;

  let camX = s.x0 ?? 0;
  let camY = s.y0 ?? 0;
  let actorX = s.actorX0 ?? null;
  let walking = false;
  let dir = s.dir ?? ((s.actorX1 ?? 0) < (s.actorX0 ?? 0) ? -1 : 1);
  let zoom = s.zoom ?? 1.0;
  let focusX = s.focusX ?? 0.5;
  let focusY = s.focusY ?? 0.55;

  if (s.type === 'follow') {
    const ax0 = s.actorX0 ?? 120;
    const ax1 = s.actorX1 ?? ax0;
    const walkDist = Math.abs(ax1 - ax0);
    const targetSpeed = s.speed ?? 26;
    // Continuous multi-segment patrol/exploration: walk -> inspect -> advance -> lookback -> finish
    const segDur = Math.max(4.0, Math.min(shotDur * 0.88, walkDist / targetSpeed));
    if (shotDur <= segDur * 1.45) {
      const startPad = Math.min(1.2, shotDur * 0.08);
      const wU = Math.max(0, Math.min(1, (localT - startPad) / Math.max(0.1, segDur)));
      walking = localT >= startPad && localT <= startPad + segDur && walkDist > 4;
      actorX = ax0 + (ax1 - ax0) * easeInOut(wU);
    } else {
      // Long follow shot: break into walk-pause-walk-lookback cadence across the full shot duration!
      const phases = 4;
      const pSpan = shotDur / phases;
      const pIdx = Math.min(phases - 1, Math.floor(localT / pSpan));
      const pU = Math.max(0, Math.min(1, (localT - pIdx * pSpan) / pSpan));
      const wps = [ax0, ax0 + (ax1 - ax0) * 0.36, ax0 + (ax1 - ax0) * 0.68, ax0 + (ax1 - ax0) * 0.86, ax1];
      const aStart = wps[pIdx];
      const aEnd = wps[pIdx + 1];
      const legDist = Math.abs(aEnd - aStart);
      const legMoveU = Math.min(0.76, Math.max(0.32, (legDist / targetSpeed) / pSpan));
      if (pU < legMoveU && legDist > 3) {
        walking = true;
        actorX = aStart + (aEnd - aStart) * easeInOut(pU / legMoveU);
      } else {
        walking = false;
        actorX = aEnd;
        // Brief nervous look-back during pause on phase 1/2
        if (pIdx === 1 && pU > legMoveU + 0.08 && pU < 0.92) dir = -dir;
      }
    }
    const leadOffset = dir > 0 ? W * 0.36 : W * 0.64;
    camX = Math.max(0, Math.min(worldW - W, actorX - leadOffset));
    camY = s.y0 ?? 0;
    // Alternate wide (1x) and medium (1.5x) close-follow on sub-cuts
    if (!s.zoom && subCount > 1) {
      zoom = (subIdx % 2 === 1) ? 1.5 : 1.0;
      focusX = Math.max(0.22, Math.min(0.78, (actorX - camX) / W));
      focusY = 0.62;
    }
  } else if (s.type === 'vertical' || s.type === 'pan') {
    const dx = (s.x1 ?? s.x0 ?? 0) - (s.x0 ?? 0);
    const dy = (s.y1 ?? s.y0 ?? 0) - (s.y0 ?? 0);
    const dist = Math.hypot(dx, dy);
    const targetSpeed = s.speed ?? 24;
    const moveSec = Math.min(shotDur * 0.84, Math.max(3.5, dist / targetSpeed));
    const moveStart = Math.min(shotDur * 0.08, 1.5);
    const mU = Math.max(0, Math.min(1, (localT - moveStart) / Math.max(0.1, moveSec)));
    const e = easeInOut(mU);
    camX = Math.max(0, Math.min(worldW - W, (s.x0 ?? 0) + dx * e));
    camY = Math.max(0, Math.min(worldH - H, (s.y0 ?? 0) + dy * e));
    if (!s.zoom && subCount > 1) {
      zoom = (subIdx % 2 === 1) ? 1.5 : 1.0;
      focusX = 0.5;
      focusY = 0.52;
    }
  } else if (s.type === 'horror') {
    camX = Math.max(0, Math.min(worldW - W, s.x0 ?? 0));
    camY = Math.max(0, Math.min(worldH - H, s.y0 ?? 0));
    actorX = s.actorX0 ?? null;
    // Escalating dread cuts: Wide (1x) -> Medium (1.5x) -> Tight Horror Close-Up (2x)!
    if (!s.zoom) {
      if (localU < 0.34) zoom = 1.0;
      else if (localU < 0.68) zoom = 1.5;
      else zoom = 2.0;
    }
    focusX = s.focusX ?? 0.64;
    focusY = s.focusY ?? 0.54;
  } else if (s.type === 'pov') {
    camX = Math.max(0, Math.min(worldW - W, s.x0 ?? 0));
    camY = Math.max(0, Math.min(worldH - H, s.y0 ?? 0));
    actorX = null;
    // 1st-person POV alternates 1x wide scan and 1.5x focused inspection
    if (!s.zoom) zoom = (subIdx % 2 === 1) ? 1.5 : 1.0;
    focusX = s.focusX ?? (0.48 + 0.14 * Math.sin(localU * Math.PI * 2));
    focusY = s.focusY ?? 0.52;
  } else {
    // 'hold' establishing -> alternates 1x wide and 1.5x detail cut on long holds
    camX = Math.max(0, Math.min(worldW - W, s.x0 ?? 0));
    camY = Math.max(0, Math.min(worldH - H, s.y0 ?? 0));
    actorX = s.actorX0 ?? null;
    if (!s.zoom && subCount > 1 && subIdx % 2 === 1) {
      zoom = 1.5;
      focusX = s.focusX ?? 0.45;
      focusY = s.focusY ?? 0.56;
    }
  }

  return {
    index: idx,
    subIdx,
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
