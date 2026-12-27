// @ts-check
// Unified continuous-film harness for Miya's Exit Interview (Plan B — Local GPU Pixelcore).
// Handles:
//   - URL query overrides (?duration=N&from=T0&q=high|med|low|auto&seed=S)
//   - Paragraph-synced camera keyframe scaling (normalized u in 0..1 -> exact chapter seconds)
//   - Fast incremental update(dt) for hardware GPU step-mode recording AND exact time(t) seeking
//   - Clean hooks for both headless GPU capture (__px) and interactive browser preview (__demo)

import {
  createApp, setFrame, setStyle, STEP, createPathCamera,
} from '../engine/pixelcore.js';
import { makeMysteryStack, makeMysteryEnv, registerMysteryPalette } from './palette.js';

/**
 * Convert normalized camera keyframes [{ u: 0..1, x, y }] (or timed [{ t, x, y }]) into
 * absolute seconds matching the requested chapter duration.
 * @param {Array<{ u?: number, t?: number, x: number, y: number, ease?: (k: number) => number }>} keys
 * @param {number} duration
 */
export function resolveCameraKeys(keys, duration) {
  if (!keys.length) return [{ t: 0, x: 0, y: 0 }, { t: duration, x: 0, y: 0 }];
  if (typeof keys[0].u === 'number') {
    return keys.map((k) => ({ ...k, t: Number(k.u) * duration }));
  }
  const origDur = Math.max(0.001, keys[keys.length - 1].t ?? duration);
  const scale = duration / origDur;
  return keys.map((k) => ({ ...k, t: (k.t ?? 0) * scale }));
}

/**
 * Boot a continuous Miya's Exit Interview pixelcore film chapter.
 * @param {{
 *   width?: number,
 *   height?: number,
 *   worldW?: number,
 *   worldH?: number,
 *   duration?: number,
 *   seed?: number,
 *   stack?: any,
 *   envOverrides?: Record<string, any>,
 *   extraRamps?: number[][],
 *   cameraKeys: Array<{ u?: number, t?: number, x: number, y: number, ease?: (k: number) => number }>,
 *   paintWorld: (ctx: any, helpers: { stack: any, env: any, seed: number, W: number, H: number, worldW: number, worldH: number }) => void,
 *   setupScene: (ctx: { app: any, stack: any, env: any, duration: number, seed: number, W: number, H: number, worldW: number, worldH: number, camera: any }) => {
 *     update: (dt: number, simT: number) => void,
 *     reset: () => void,
 *     render: (r: any, t: number) => void,
 *     registerRamps?: Record<string, number[]>,
 *     inspect?: () => Record<string, any>,
 *     boxes?: () => any[],
 *   }
 * }} cfg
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

  const resolvedKeys = resolveCameraKeys(cfg.cameraKeys, duration);

  const sceneFactory = (app) => {
    const path = createPathCamera(resolvedKeys);
    let simT = 0;

    const camera = {
      x: resolvedKeys[0].x,
      y: resolvedKeys[0].y,
      interp(alpha, out) {
        const t = app.timeOverride ?? (app.loop.frame + alpha) * STEP + app.timeOffset;
        const clamped = Math.min(Math.max(t, 0), duration);
        path.at(clamped);
        out.x = path.x;
        out.y = path.y;
      },
    };

    const hooks = cfg.setupScene({ app, stack, env, duration, seed, W, H, worldW, worldH, camera });

    const stepSim = (dt) => {
      if (dt > 0) simT += dt;
      hooks.update(dt, simT);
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
        hooks.render(r, t);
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

  // Attach bakeScene cleanly so sceneFactory has zero extra imports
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

  // Expose interactive preview controller
  /** @type {any} */ (globalThis).__demo = { app, duration, worldW, worldH, W, H };
  app.start();
  return app;
}
