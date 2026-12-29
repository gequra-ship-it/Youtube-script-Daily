// @ts-check
// Unified cinema-shot film harness for Miya's Exit Interview (Plan B — Local GPU Pixelcore).
// Supports:
//   - Multi-shot cinematic editing (`shots: [...]`) eliminating monotonous L->R pans and slow-pan pixel judder:
//       * 'hold' / 'pov' / 'horror' : locked camera (0px judder), living weather/flashlight/entities
//       * 'follow'                  : tracks moving protagonist at natural walking speed (smooth 1px+/frame)
//       * 'pan' / 'vertical'        : intentional smooth horizontal/vertical camera moves (e.g. shaft descent)
//   - Legacy `cameraKeys` compatibility for existing samples (knock-sample)
//   - Fast incremental update(dt) for hardware GPU step-mode recording AND exact time(t) seeking

import {
  createApp, setFrame, setStyle, STEP, createPathCamera,
} from '../engine/pixelcore.js';
import { makeMysteryStack, makeMysteryEnv, registerMysteryPalette } from './palette.js';

/**
 * Convert normalized camera keyframes [{ u: 0..1, x, y }] (or timed [{ t, x, y }]) into
 * absolute seconds matching the requested chapter duration.
 */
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
 * Each shot: { u0, u1, type, x0, y0, x1?, y1?, actorX0?, actorX1?, dir?, pov?, label? }
 * Moves only when intentionally tracking/descending (at smooth >=18 px/s or locked hold = zero judder).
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
  const localT = localU * span * duration;
  const shotDur = span * duration;

  // Brief 0.22s dark transition fade right on shot cuts (never on very start/end)
  let cutFade = 0;
  if (idx > 0 && localT < 0.22) cutFade = 1 - localT / 0.22;
  else if (idx < shots.length - 1 && shotDur - localT < 0.22) cutFade = 1 - (shotDur - localT) / 0.22;

  let camX = s.x0 ?? 0;
  let camY = s.y0 ?? 0;
  let actorX = s.actorX0 ?? null;
  let walking = false;

  if (s.type === 'follow') {
    // Protagonist walks across a deliberate distance at smooth >=22px/s, then pauses to inspect/react
    const walkDist = Math.abs((s.actorX1 ?? s.actorX0) - (s.actorX0 ?? 0));
    const targetSpeed = s.speed ?? 26; // ~1.08 internal px/frame @ 24fps -> buttery smooth!
    const walkSec = Math.min(shotDur * 0.72, Math.max(2.5, walkDist / targetSpeed));
    const walkStart = Math.min(shotDur * 0.14, 2.2);
    const wU = Math.max(0, Math.min(1, (localT - walkStart) / Math.max(0.1, walkSec)));
    walking = localT >= walkStart && localT <= walkStart + walkSec && walkDist > 4;
    const ax0 = s.actorX0 ?? 120;
    const ax1 = s.actorX1 ?? ax0;
    actorX = ax0 + (ax1 - ax0) * easeInOut(wU);
    // Keep protagonist framed in the trailing third so the viewer sees what lies ahead
    const dir = ax1 >= ax0 ? 1 : -1;
    const leadOffset = dir > 0 ? W * 0.34 : W * 0.66;
    camX = Math.max(0, Math.min(worldW - W, actorX - leadOffset));
    camY = s.y0 ?? 0;
  } else if (s.type === 'vertical' || s.type === 'pan') {
    const dx = (s.x1 ?? s.x0 ?? 0) - (s.x0 ?? 0);
    const dy = (s.y1 ?? s.y0 ?? 0) - (s.y0 ?? 0);
    const dist = Math.hypot(dx, dy);
    const targetSpeed = s.speed ?? 24;
    const moveSec = Math.min(shotDur * 0.78, Math.max(3.0, dist / targetSpeed));
    const moveStart = Math.min(shotDur * 0.12, 2.0);
    const mU = Math.max(0, Math.min(1, (localT - moveStart) / Math.max(0.1, moveSec)));
    const e = easeInOut(mU);
    camX = Math.max(0, Math.min(worldW - W, (s.x0 ?? 0) + dx * e));
    camY = Math.max(0, Math.min(worldH - H, (s.y0 ?? 0) + dy * e));
  } else {
    // 'hold', 'pov', 'horror' -> rock-steady camera (zero pixel judder!)
    camX = Math.max(0, Math.min(worldW - W, s.x0 ?? 0));
    camY = Math.max(0, Math.min(worldH - H, s.y0 ?? 0));
    actorX = s.actorX0 ?? null;
  }

  return {
    index: idx,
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
    dir: s.dir ?? ((s.actorX1 ?? 0) < (s.actorX0 ?? 0) ? -1 : 1),
  };
}

/**
 * Boot a Miya's Exit Interview pixelcore film chapter (supports both multi-shot `shots` and legacy `cameraKeys`).
 */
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
      : { camX: resolvedKeys[0].x, camY: resolvedKeys[0].y };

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
      hooks.update(dt, simT, getShot(simT));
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
        hooks.render(r, t, getShot(t));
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
