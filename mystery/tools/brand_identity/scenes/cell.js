// Cover "The Ones That Got Out": a cell from inside, its door standing open. ?shape=wide (356 dots wide, got_out.py takes 320) or square. Light, chair and prints are laid by got_out.py.
import * as P from '../../../pixelcore/sets/palette.js';
import { createMysteryFilm } from '../../../pixelcore/sets/film.js';
import { createSpace, spaceStack } from '../../../pixelcore/sets/scene3d.js';
const sq = new URLSearchParams(location.search).get('shape') === 'square', W = sq ? 224 : 356, H = 180, HY = 68, EYE = 1.5, PPM = 42, GRADE = 'night';
const space = createSpace({ rig: 'room', W, H, worldW: W, worldH: H, f: 205, horizon: HY / H, hero: PPM * 1.75, ground: Math.round(HY + EYE * PPM), grade: GRADE, seed: 7, air: [12, 26], ambient: [0.3, 0.33, 0.42] });
const CELL = { k: 'grid', ramp: 'STEEL', tone: 2.9, cw: 1.25, ch: 1.05, vary: 0.5, joint: 1.1, calm: true }, CFLOOR = { k: 'grid', ramp: 'STEEL', tone: 2.5, cw: 0.62, ch: 0.62, vary: 0.7, joint: 0.9, wet: 0.3, calm: true }, HALLW = { k: 'grid', ramp: 'PLASTER', tone: 4, cw: 1.4, ch: 1.3, vary: 0.3, joint: 1, calm: true };
function build(s, C, o) {
    const zb = 4.4, h = 3.0, L = C - (o.left ?? 3), R = C + (o.right ?? 2.6), a = C - 1.1, b = C + 1.1, end = 15, zd = zb + 0.4;
    s.floor({ x0: L, x1: R, z0: 0.4, z1: zb, mat: CFLOOR }); s.ceiling({ x0: L, x1: R, z0: 0.5, z1: zb, y: h, mat: CELL });
    s.wall({ from: [L, zb], to: [R, zb], y1: h, mat: CELL, seed: 11, holes: [{ at: C - L, w: 1.15, h: 2.12, kind: 'door', depth: 0.4, jamb: 'ironLight', frame: 0.12 }] });
    s.wall({ from: [L, 0.4], to: [L, zb], y1: h, mat: CELL, back: false, seed: 12 }); s.wall({ from: [R, zb], to: [R, 0.4], y1: h, mat: CELL, back: false, seed: 13 });
    s.floor({ x0: a, x1: b, z0: zb, z1: end, mat: HALLW, wet: 0.4 }); s.ceiling({ x0: a, x1: b, z0: zd, z1: end, y: 2.7, mat: HALLW });
    s.wall({ from: [a, zd], to: [a, end], y1: 2.7, mat: HALLW, back: false, seed: 51 }); s.wall({ from: [b, end], to: [b, zd], y1: 2.7, mat: HALLW, back: false, seed: 52 }); s.wall({ from: [a, end], to: [b, end], y1: 2.7, mat: HALLW, back: false, seed: 53 });
    // the door itself: a hand thick, pushed inwards, hanging from its right post
    const hx = C + 0.6, t = o.turn ?? 2.15, q = [-Math.cos(t), -Math.sin(t)], w = 1.12, mx = hx + q[0] * w / 2 + 0.05, mz = zb - 0.06 + q[1] * w / 2;
    s.box({ x: mx, z: mz, w, d: 0.14, y: 0.03, h: 2.06, mat: 'steel', yaw: Math.atan2(q[1], q[0]), tone: -0.3, decals: { front: [{ kind: 'rect', u0: 0.3, u1: 0.82, v0: 1.35, v1: 1.6, mat: 'black' }, { kind: 'rect', u0: 0.12, u1: 1, v0: 0.5, v1: 0.6, mat: 'ironLight' }], back: [{ kind: 'rect', u0: 0.3, u1: 0.82, v0: 1.35, v1: 1.6, mat: 'black' }, { kind: 'rect', u0: 0.1, u1: 1.02, v0: 0.95, v1: 1.06, mat: 'ironLight' }, { kind: 'rect', u0: 0.1, u1: 1.02, v0: 0.3, v1: 0.4, mat: 'ironLight' }] } });
}
await createMysteryFilm({
  width: W, height: H, worldW: W, worldH: H, seed: 7, duration: 10, stack: spaceStack({ grade: GRADE }), envOverrides: { ...P.gradeEnv(GRADE), air: 'clean' }, cameraKeys: [{ t: 0, x: 0, y: 0 }, { t: 10, x: 0, y: 0 }],
  paintWorld({ layers }) { build(space, W / 2 / space.ppm, sq ? { left: 2.1, right: 2.2 } : {}); space.bake(layers.space); },
  buildPalette({ env }) { return P.fitMysteryPalette(env, { layers: [], ramps: [P.RAMPS.GLOW, P.RAMPS.RED], exact: [space.colors(env, { max: 60 })] }); },
  setupScene() { return { onBaked({ renderer, layer }) { space.attach(renderer, layer('space')); }, reset() {}, update() {}, render(r, t) { space.render(r, { camX: 0, camY: 0, t, defocus: 0 }); space.lights(r, { camX: 0, camY: 0, t }); } }; },
});
