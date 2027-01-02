// Cover "Incident Logs", 320 x 180 dots: the table of the same room from above, at a slant. Metres; y = 0 is the table top.
import * as P from '../../../pixelcore/sets/palette.js';
import { createMysteryFilm } from '../../../pixelcore/sets/film.js';
import { THINGS } from '../../../pixelcore/sets/things/institution.js';
import { createSpace, spaceStack } from '../../../pixelcore/sets/scene3d.js';
const q = new URLSearchParams(location.search), W = Number(q.get('w') ?? 320), H = 180, GRADE = 'archive', F = 430, SX = Number(q.get('sx') ?? 0);
const space = createSpace({ rig: 'room', W, H, worldW: W, worldH: H, ground: Number(q.get('g') ?? 146), grade: GRADE, seed: 5, hero: 1.75 * 330, f: F, horizon: Number(q.get('hz') ?? -0.60), air: [9, 26] });
const L = space.lane, CX = W / 2 / space.ppm, X = (px) => (px - SX) / space.ppm, things = [];
const put = (kind, o) => { THINGS[kind].paint({ space }, o); things.push([THINGS[kind], o]); };
function build(s) {
  s.floor({ x0: CX - 4, x1: CX + 4, z0: 0.4, z1: 2.02, mat: { k: 'board', ramp: 'TIMBER', tone: 3, cw: 0.16, ch: 2.6, vary: 1.2, joint: 1.3 } });
  s.box({ x: CX, z: 2.04, y: -0.05, w: 7, h: 0.06, d: 0.05, mat: 'wood', tone: 1 });
  // the case file lies open
  const man = { k: 'plain', ramp: 'SAND', tone: 3.6 }, pap = { k: 'plain', ramp: 'PAPER', tone: 3 };
  s.box({ x: X(52), z: L - 0.08, w: 0.27, h: 0.006, d: 0.36, mat: man, yaw: 0.2 }); s.box({ x: X(128), z: L - 0.03, w: 0.27, h: 0.006, d: 0.36, mat: man, yaw: 0.2 });
  s.box({ x: X(126), z: L - 0.04, y: 0.006, w: 0.22, h: 0.004, d: 0.31, mat: pap, yaw: 0.14 }); s.box({ x: X(56), z: L - 0.08, y: 0.006, w: 0.21, h: 0.003, d: 0.3, mat: pap, yaw: 0.27 });
  s.lamp({ x: X(150), y: 0.95, z: L + 0.25, kind: 'down', color: 'lamp', k: 2.4, r: 3.4, angle: 64, fixture: false, people: false });
}
await createMysteryFilm({
  width: W, height: H, worldW: W, worldH: H, seed: 7, duration: 10, stack: spaceStack({ grade: GRADE }), envOverrides: { ...P.gradeEnv(GRADE), air: 'clean' }, cameraKeys: [{ t: 0, x: 0, y: 0 }, { t: 10, x: 0, y: 0 }],
  paintWorld({ layers }) { build(space); space.bake(layers.space); },
  buildPalette({ env }) { return P.fitMysteryPalette(env, { layers: [], ramps: [P.RAMPS.GLOW], exact: [space.colors(env, { max: 150 })] }); },
  setupScene() { return { onBaked({ renderer, layer }) { space.attach(renderer, layer('space')); }, reset() {}, update() {}, render(r, t) { space.render(r, { camX: 0, camY: 0, t, defocus: 0 }); space.lights(r, { camX: 0, camY: 0, t }); for (const [d, o] of things) d.draw?.(r, t, o); const p = (x, y, z) => { const g = space.project(x, y, z, 0, 0); return [Math.round(g.x), Math.round(g.y)]; }; console.log('proj', JSON.stringify([p(X(126), 0.01, L - 0.04)])); } }; },
});
