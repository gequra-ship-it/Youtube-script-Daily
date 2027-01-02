// The interview room of the banner, 640 x 360 dots, seen from the interviewer's chair: only what does not move. He, the lamp, the table and the words are laid by banner.py.
import * as P from '../../../pixelcore/sets/palette.js';
import { createMysteryFilm } from '../../../pixelcore/sets/film.js';
import { createSpace, spaceStack } from '../../../pixelcore/sets/scene3d.js';
const W = 640, H = 360, GRADE = 'archive', PPM = 86, EYE = 1.27, HY = 140, F = 430;
const space = createSpace({ rig: 'room', W, H, worldW: W, worldH: H, ground: Math.round(HY + EYE * PPM), grade: GRADE, seed: 7, hero: PPM * 1.75, f: F, horizon: HY / H, air: [9, 26], ambient: [0.05, 0.062, 0.095] });
const L = space.lane, CX = W / 2 / space.ppm, at = (px, z) => CX + (px - W / 2) * z / F;
function build(s) {
  const zb = L, xl = at(-60, zb), xr = at(700, zb), h = 2.86;
  const wall = { k: 'course', ramp: 'SLATE', tone: 2.9, cw: 0.5, ch: 0.2, vary: 0.7, joint: 1.1, marks: 0.02 }, roof = { k: 'grid', ramp: 'SLATE', tone: 1.7, cw: 1.2, ch: 1.2, vary: 0.2, joint: 1 };
  s.floor({ x0: xl, x1: xr, z0: 0.4, z1: zb, mat: 'tileFloor', wet: 0.3 }); s.ceiling({ x0: xl, x1: xr, z0: 0.4, z1: zb, y: h, mat: roof });
  s.wall({ from: [xl, 0.4], to: [xl, zb], y1: h, mat: wall }); s.wall({ from: [xr, zb], to: [xr, 0.4], y1: h, mat: wall });
  const door = at(574, zb); s.wall({ from: [xl, zb], to: [xr, zb], y1: h, mat: wall, holes: [{ at: door - xl, w: 0.98, h: 2.08, kind: 'gap' }], decals: [{ kind: 'pipe', u0: 0.95, u1: 1.06, v0: 0, v1: h }] });
  // the corridor behind the open door runs on along the line of sight, so that one sees down to its end
  const d = [door - CX, zb], n = Math.hypot(...d), e = [d[0] / n, d[1] / n], q = [e[1], -e[0]], A = (u, v) => [door + e[0] * u + q[0] * v, zb + 0.25 + e[1] * u + q[1] * v], len = 15, w = 0.95;
  const poly = [A(-0.3, -w - 0.3), A(-0.3, w + 0.3), A(len, w), A(len, -w)], pale = { k: 'grid', ramp: 'BRINE', tone: 3.2, cw: 0.5, ch: 0.5, vary: 0.5, joint: 1 };
  s.floor({ poly, mat: 'lino', wet: 0.5 }); s.ceiling({ poly, y: 2.6, mat: 'ceiling' });
  s.wall({ from: A(0, -w), to: A(len, -w), y1: 2.6, mat: pale }); s.wall({ from: A(len, w), to: A(0, w), y1: 2.6, mat: pale }); s.wall({ from: A(len, -w), to: A(len, w), y1: 2.6, mat: pale, decals: [{ kind: 'door', u0: w - 0.45, u1: w + 0.45, v0: 0, v1: 2.05, lit: true, pane: true }] });
  for (const u of [1.4, 4.2, 7.6, 12]) { const c = A(u, 0); s.lamp({ x: c[0], y: 2.5, z: c[1], kind: 'bulb', color: 'cold', k: 2.1, r: 7, people: false }); }
  s.lamp({ x: door, y: 1.5, z: zb - 0.15, kind: 'pane', dir: [-0.45, -0.2, -1], color: 'cold', k: 1.1, r: 5 });
  s.lamp({ x: at(150, zb), y: 1.9, z: zb - 1.1, kind: 'bulb', color: 'lamp', k: 0.7, r: 3.4, fixture: false, shadow: false, people: false });
}
await createMysteryFilm({
  width: W, height: H, worldW: W, worldH: H, seed: 7, duration: 10, stack: spaceStack({ grade: GRADE }), envOverrides: { ...P.gradeEnv(GRADE), air: 'clean' }, cameraKeys: [{ t: 0, x: 0, y: 0 }, { t: 10, x: 0, y: 0 }],
  paintWorld({ layers }) { build(space); space.bake(layers.space); },
  buildPalette({ env }) { return P.fitMysteryPalette(env, { layers: [], ramps: [], exact: [space.colors(env, { max: 110 })] }); },
  setupScene() { return { onBaked({ renderer, layer }) { space.attach(renderer, layer('space')); }, reset() {}, update() {}, render(r, t) { space.render(r, { camX: 0, camY: 0, t, defocus: 0 }); space.lights(r, { camX: 0, camY: 0, t }); } }; },
});
