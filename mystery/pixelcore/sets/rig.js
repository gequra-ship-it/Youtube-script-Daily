// @ts-check
// rig — small joints and steps by hand: two bones, a foot that holds, the plan of a walk, a cord, and the old thin actor.
//
//   solveIK2()               two bones to a target (knees bend forward with -dir, elbows back with +dir)
//   evalFootGait()           one foot of a walk that goes on: planted it stands still in the world when the body goes gaitCycle(ampX, stance) px a round
//   evalFootsteps()          all the steps of a walk from here to there, by distance: it begins and ends with the feet side by side, no slip, no pop
//   createVerletChain()      a hanging chain (new work: PHYSICS_EFFECTS.rope in physics.js)
//   evalDrop2D()             one thing that falls, hops and lies flat (new work: bakeBodies2D in physics.js)
//   drawPendulumLamp()       the lamp on a cord (new work: PHYSICS_EFFECTS.pendulum)
//
//   *** createArticulatedActor() and CHARACTER_ROLES are NOT FOR FILMS. The people of the films are createPerson() in people.js, on the body of the
//   *** protagonist. The thin actor stays for old test pages only.

import { Z } from '../engine/pixelcore.js';
import { SLATE, BRONZE, RED, GLOW, LIGHT_COLORS } from './palette.js';
import { evalPendulum, hop } from './physics.js';

const TAU = Math.PI * 2;
const clamp = (/** @type {number} */ v, /** @type {number} */ a, /** @type {number} */ b) => (v < a ? a : v > b ? b : v);
const smooth = (/** @type {number} */ u) => { const c = clamp(u, 0, 1); return c * c * (3 - 2 * c); };

/**
 * Solve 2-bone 2D IK from anchor (ax, ay) to target (tx, ty) with bone lengths L1, L2.
 * In screen coords (+x right, +y down):
 *   - For legs pointing down: bendDir = -dir bends knee FORWARD (+dir).
 *   - For arms pointing down/forward: bendDir = +dir bends elbow BACKWARD (-dir).
 */
export function solveIK2(ax, ay, tx, ty, L1, L2, bendDir = 1) {
  const dx = tx - ax;
  const dy = ty - ay;
  const maxReach = Math.max(0.1, L1 + L2 - 0.05);
  const minReach = Math.max(0.1, Math.abs(L1 - L2) + 0.05);
  const rawDist = Math.hypot(dx, dy) || 0.001;
  const dist = Math.max(minReach, Math.min(maxReach, rawDist));
  const baseA = Math.atan2(dy, dx);
  const cosA = Math.max(-1, Math.min(1, (L1 * L1 + dist * dist - L2 * L2) / (2 * L1 * dist)));
  const a1 = baseA + bendDir * Math.acos(cosA);
  const mx = ax + Math.cos(a1) * L1;
  const my = ay + Math.sin(a1) * L1;
  const ux = dx / rawDist;
  const uy = dy / rawDist;
  return { mx, my, ex: ax + ux * dist, ey: ay + uy * dist };
}

/** px the body goes in one round of evalFootGait() for its planted feet to stand still */
export const gaitCycle = (/** @type {number} */ ampX, /** @type {number} */ stance = 0.5) => (2 * ampX) / stance;
/**
 * A foot against its hip at phase `p` (radians, growing with the way). On the ground it goes back at an even pace from +ampX to -ampX (so it holds its px of the
 * world); in the air it swings forward, lifted. stance: share of the round it stands, 0.62 a walk, 0.38 a run.
 */
export function evalFootGait(/** @type {number} */ p, /** @type {number} */ dir, /** @type {number} */ ampX, /** @type {number} */ ampY, stance = 0.5) {
  const r = (p - Math.PI / 2) / TAU, u = r - Math.floor(r);
  if (u < stance) return { stepX: ampX * (1 - (2 * u) / stance) * dir, liftY: 0, inAir: false };
  const s = (u - stance) / (1 - stance), liftY = Math.sin(Math.PI * s) * ampY;
  return { stepX: ampX * (2 * smooth(s) - 1) * dir, liftY, inAir: liftY > 0.01 };
}
/**
 * The steps of a walk of D px, at d px of it. Every foot stands on one px of the floor until it is carried to the next; the last swing closes the feet.
 * x is px along the walk from where the body started, y px up, swing 0..1 or -1 on the ground.
 * @param {number} d @param {number} D @param {{ step?: number, lift?: number, double?: number }} [o] double: share of a step with both feet down
 */
export function evalFootsteps(d, D, { step = 26, lift = 5, double = 0.24 } = {}) {
  const N = Math.max(1, Math.ceil(D / step)), S = D / N, out = [{ x: 0, y: 0, swing: -1 }, { x: 0, y: 0, swing: -1 }]; if (!(D > 0)) return { A: out[0], B: out[1] };
  for (let i = 1; i <= N + 1; i++) {
    const F = out[(i - 1) % 2], from = Math.max(0, i - 2) * S, to = Math.min(i, N) * S, a = Math.max(0, (i - 1.5 + double) * S), b = Math.min(D, (i - 0.5 - double) * S);
    if (d <= a) break; if (d >= b) { F.x = to; F.y = 0; F.swing = -1; continue; }
    const s = (d - a) / (b - a); F.x = from + (to - from) * smooth(s); F.y = lift * Math.sin(Math.PI * s); F.swing = s;
  }
  return { A: out[0], B: out[1] };
}

/** A hanging chain. The wind (px/s) pushes it against its own speed, so a body that walks trails its cloth by a few degrees and no more; a jump of its anchor carries it along. */
export function createVerletChain(n = 5, segLen = 4, x0 = 0, y0 = 0, /** @type {any} */ opts = {}) {
  const keep = opts.damping ?? 0.97, g = opts.gravity ?? 600, rounds = opts.iterations ?? 8, drag = opts.windResponse ?? 3;
  const pts = Array.from({ length: n }, (_, i) => ({ x: x0, y: y0 + i * segLen, ox: x0, oy: y0 + i * segLen })); let last = 1 / 60;
  return {
    pts, segLen,
    reset(/** @type {number} */ x, /** @type {number} */ y) { pts.forEach((p, i) => { p.x = p.ox = x; p.y = p.oy = y + i * segLen; }); },
    step(/** @type {number} */ ax, /** @type {number} */ ay, windX = 0, dt = 1 / 60) {
      const jx = ax - pts[0].x, jy = ay - pts[0].y;
      if (Math.hypot(jx, jy) > 24) for (const p of pts) { p.x += jx; p.ox += jx; p.y += jy; p.oy += jy; }
      pts[0].x = pts[0].ox = ax; pts[0].y = pts[0].oy = ay; if (!(dt > 0)) return;
      const h = Math.min(0.05, dt), f = (Math.pow(keep, h * 60) * h) / last; last = h;
      for (let i = 1; i < n; i++) { const p = pts[i], vx = (p.x - p.ox) * f, vy = (p.y - p.oy) * f; p.ox = p.x; p.oy = p.y; p.x += vx + (windX - vx / h) * drag * h * h; p.y += vy + (g - (vy / h) * drag) * h * h; }
      for (let it = 0; it < rounds; it++) for (let i = 1; i < n; i++) { const a = pts[i - 1], b = pts[i], dx = b.x - a.x, dy = b.y - a.y, q = Math.hypot(dx, dy) || 0.001, k = (q - segLen) / q; if (i === 1) { b.x -= dx * k; b.y -= dy * k; } else { a.x += dx * k * 0.5; a.y += dy * k * 0.5; b.x -= dx * k * 0.5; b.y -= dy * k * 0.5; } }
    },
    draw(/** @type {any} */ batch, /** @type {number} */ width, /** @type {number} */ dark, /** @type {number | null} */ light = null, shift = 0) {
      for (let i = 0; i < n - 1; i++) { const p = pts[i], q = pts[i + 1]; batch.line(Math.round(p.x), Math.round(p.y), Math.round(q.x), Math.round(q.y), width, dark); if (light !== null && width > 2) batch.line(Math.round(p.x) + shift, Math.round(p.y), Math.round(q.x) + shift, Math.round(q.y), Math.max(1, width - 2), light); }
    },
  };
}

/** One thing that falls from (x0, y0) at dropT: a pure function of t at any cost-free moment; it comes to rest lying flat (a whole half turn). */
export function evalDrop2D(/** @type {number} */ t, /** @type {any} */ cfg = {}) {
  const x0 = cfg.x0 ?? 240, y0 = cfg.y0 ?? 100, a0 = cfg.ang0 ?? 0, s = t - (cfg.dropT ?? 0); if (s < 0) return { active: false, x: x0, y: y0, ang: a0, bounced: false, impactFlash: 0 };
  const g = cfg.gravity ?? 460, e = cfg.bounce ?? 0.44, q = { x: x0, y: y0, vx: cfg.vx ?? -36, vy: cfg.vy ?? 0, floor: cfg.floorY ?? 212, g, e }, P = hop(s, q);
  const T1 = (-q.vy + Math.sqrt(Math.max(0, q.vy * q.vy + 2 * g * Math.max(0, q.floor - y0)))) / g; let v = (q.vy + g * T1) * e, T = T1, last = T1; while (v > 12) { const d = (2 * v) / g; if (s >= T + d) last = T + d; T += d; v *= e; }
  // the turn runs down with the bounces and ends on the half turn that lies nearest to where its spin would carry it
  const free = a0 + (cfg.vang ?? -4.5) * (T1 + (T - T1) * 0.6), end = Math.round(free / Math.PI) * Math.PI, u = clamp(s / Math.max(0.01, T), 0, 1);
  return { active: true, x: P.x, y: P.y, ang: a0 + (end - a0) * (u * (1.6 - 0.6 * u * u)), bounced: P.n > 0, impactFlash: s < T1 ? 0 : Math.max(0, 1 - (s - last) * 4.5) };
}

/** The lamp on a cord: the period comes from `len`, the swing dies down after `t0`, the beam is fast to the shade. */
export function drawPendulumLamp(/** @type {any} */ r, /** @type {number} */ t, /** @type {any} */ cfg = {}) {
  const x = cfg.x ?? 240, y = cfg.y ?? 34, len = cfg.len ?? 40, { swing } = evalPendulum(t, { len, amp: cfg.amp ?? 0.12, t0: cfg.t0, phase: cfg.phase, zeta: cfg.zeta ?? 0.008, idle: cfg.idle }), lx = x + Math.sin(swing) * len, ly = y + Math.cos(swing) * len, fl = cfg.flicker && Math.sin(t * 27 + (cfg.phase ?? 0)) > 0.93 ? 0.35 : 1, z = cfg.z ?? Z.PROP;
  r.batch.style({ z: z - 0.02, occ: 0, emis: 0 }).line(Math.round(x), Math.round(y), Math.round(lx), Math.round(ly), 1, SLATE[1]).rect(Math.round(lx) - 6, Math.round(ly) - 2, 12, 4, SLATE[2]);
  r.batch.style({ z: z - 0.03, occ: 0, emis: Math.round(190 * fl) }).rect(Math.round(lx) - 3, Math.round(ly) + 2, 6, 3, GLOW[3]);
  r.addLight({ name: cfg.name ?? `pendulum_${Math.round(x)}`, x: lx, y: ly + 4, color: cfg.color ?? LIGHT_COLORS.lamp, intensity: (cfg.intensity ?? 1.85) * fl, radius: cfg.radius ?? 250, kind: 'spot', dir: Math.PI / 2 - swing, angle: cfg.angle ?? 44, edge: cfg.edge ?? 18, width: cfg.width ?? 10, scatter: cfg.scatter ?? 0.62, front: 10 });
  return { x: lx, y: ly, swing };
}

/** @deprecated the colours of the thin actor; the roles of the films are ROLES in people.js */
export const CHARACTER_ROLES = {
  researcher: {
    scale: 1.0,
    coat: [0x161b24, 0x242d3b, 0x364357, 0x4c5d75],
    pants: [0x0c1017, 0x161d28, 0x242e3e],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x12151c,
    scarf: RED[1],
    hasCoat: true,
    hasScarf: true,
  },
  guard: {
    scale: 1.03,
    coat: [0x101824, 0x1b293d, 0x2a3f5c, 0x3f5b80],
    pants: [0x0b0f16, 0x141b26, 0x1f2a3a],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x1a1d24,
    scarf: null,
    hasCoat: false,
    hasScarf: false,
  },
  doctor: {
    scale: 1.0,
    coat: [0x3d434a, 0x626b75, 0x8e98a3, 0xbac3cc],
    pants: [0x181c22, 0x272d36, 0x3a424f],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x6e757d,
    scarf: null,
    hasCoat: true,
    hasScarf: false,
  },
  nurse: {
    scale: 0.94,
    coat: [0x4c5259, 0x767e87, 0xa4acb5, 0xd0d7de],
    pants: [0x2a3038, 0x3f4752, 0x5c6673],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x2e2118,
    scarf: null,
    hasCoat: true,
    hasScarf: false,
  },
  worker: {
    scale: 1.0,
    coat: [0x142230, 0x22384f, 0x335375, 0x4b739c],
    pants: [0x111d29, 0x1c2f42, 0x2b4560],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x545960,
    scarf: null,
    hasCoat: false,
    hasScarf: false,
  },
  civilian: {
    scale: 0.98,
    coat: [0x261d16, 0x423225, 0x634b38, 0x87684f],
    pants: [0x12161d, 0x1e2530, 0x2d3747],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x211914,
    scarf: BRONZE[2],
    hasCoat: false,
    hasScarf: false,
  },
  child: {
    scale: 0.68,
    coat: [0x3d1917, 0x662723, 0x8f3832, 0xb54e47],
    pants: [0x141d2a, 0x223247, 0x364d6b],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x1e1611,
    scarf: null,
    hasCoat: false,
    hasScarf: false,
  },
  sailor: {
    scale: 1.02,
    coat: [0x3b2c12, 0x694e1f, 0x99732e, 0xc79842], // oilskin rain slicker
    pants: [0x101720, 0x1c2836, 0x2c3d52],
    skin: [0x593d2b, 0x855d42, 0xb58563, 0xd9ad8b],
    hair: 0x241d17,
    scarf: null,
    hasCoat: true,
    hasScarf: false,
  },
  astronaut: {
    scale: 1.04,
    coat: [0x4c535c, 0x76808c, 0xa5b0bd, 0xd2dbe6],
    pants: [0x3b414a, 0x5d6570, 0x86909e],
    skin: [0x162430, 0x243b4f, 0x365975, 0x5282a8], // tinted helmet visor
    hair: 0xd2dbe6,
    scarf: null,
    hasCoat: false,
    hasScarf: false,
  },
};

/** every joint of the thin actor for a state, in one place: update() and draw() and reset() read the same numbers */
function solvePose(/** @type {any} */ cfg, /** @type {any} */ st) {
  const s = cfg.scale ?? 1, legL = 15 * s, torso = 19 * s, x = st.x ?? 0, gy = st.groundY ?? 216, dir = st.dir ?? 1, t = st.t ?? 0, pose = st.pose ?? (st.walking ? 'walk' : 'stand'), walk = pose === 'walk', run = pose === 'run', climb = pose === 'climb', sit = pose === 'sit' || pose === 'row' || pose === 'drive', work = pose === 'work';
  const amp = (run ? 15 : 14) * s, stance = run ? 0.38 : 0.62, lift = (run ? 8 : 5) * s, cyc = gaitCycle(amp, stance), dist = climb ? gy : dir * x, ph = walk || run ? ((dist / cyc) % 1) * TAU : 0, crouch = sit ? 0 : st.crouch ?? (pose === 'crouch' ? 1 : work ? 0.18 : 0);
  /** @type {{ x: number, y: number, planted: boolean, swing: number }[]} */ const feet = [];
  for (const leg of [0, 1]) {
    if (sit) feet.push({ x: x + dir * (leg ? 16 : 13) * s, y: gy, planted: true, swing: 0 });
    else if ((walk || run) && st.walkTotal > 0 && st.walkD !== undefined) { const S = evalFootsteps(st.walkD, st.walkTotal, { step: 26 * s, lift }), F = leg ? S.B : S.A; feet.push({ x: x + dir * (F.x - st.walkD + (leg ? 5 : -4) * s), y: gy - F.y, planted: F.swing < 0, swing: Math.max(0, F.swing) }); }
    else if (walk || run) { const g = evalFootGait(ph + (leg ? 0 : Math.PI), dir, amp, lift, stance); feet.push({ x: x + g.stepX, y: gy - g.liftY, planted: !g.inAir, swing: 0 }); }
    else if (climb) { const P = 12 * s, up = -(gy - (st.rungY ?? 0)), u = up / (2 * P) + (leg ? 0 : 0.5), n = Math.floor(u); feet.push({ x: x + dir * 5 * s, y: gy + up - 2 * P * (n + smooth((u - n - 0.5) / 0.5)) - (leg ? P : 0), planted: false, swing: 0 }); }
    else feet.push({ x: x + dir * (leg ? 5 : -4) * s, y: gy, planted: true, swing: 0 });
  }
  // the hip rides as high as the legs on the ground let it
  let high = legL * 1.93; for (const f of feet) if (f.planted && !sit) high = Math.min(high, Math.sqrt(Math.max(1, (legL * 2 - 0.1) ** 2 - (f.x - x) ** 2)));
  const hipY = sit ? (st.seatY ?? gy - 20 * s) - 2 * s : gy - high + crouch * 14 * s - (walk || run || climb ? 0 : Math.sin(t * 1.9) * 0.3 * s + 0.3 * s);
  const lean = (walk ? 0.09 : run ? 0.22 : 0.04) + (sit ? 0.05 + (pose === 'row' ? Math.sin(t * 2.6) * 0.24 : 0) : crouch * 0.55), shX = x + dir * Math.sin(lean) * torso, shY = hipY - Math.cos(lean) * torso;
  return { s, legL, dir, t, pose, walk, run, climb, sit, work, amp, hipX: x, hipY, shX, shY, headX: shX + dir * Math.sin(lean * 0.65) * 8 * s, headY: shY - Math.cos(lean * 0.65) * 8 * s, lean, feet };
}
const limb = (/** @type {any} */ b, x0, y0, x1, y1, w, dark, light) => { b.line(Math.round(x0), Math.round(y0), Math.round(x1), Math.round(y1), w, dark); if (w > 2) b.line(Math.round(x0) - 1, Math.round(y0), Math.round(x1) - 1, Math.round(y1), Math.max(1, w - 2), light); };

/** @deprecated NOT FOR FILMS: use createPerson() in people.js. The thin actor of the old test pages, its joints put right. */
export function createArticulatedActor(/** @type {any} */ opts = {}) {
  const cfg = { .../** @type {any} */ (CHARACTER_ROLES)[opts.role ?? 'researcher'] ?? CHARACTER_ROLES.researcher, ...opts }, s = cfg.scale ?? 1, armL = 12 * s;
  const coatChain = cfg.hasCoat ? createVerletChain(5, 4.5 * s) : null, scarfChain = cfg.hasScarf && cfg.scarf ? createVerletChain(5, 3.2 * s) : null; /** @type {any} */ let shot;
  const pin = (/** @type {any} */ P) => [P.hipX - P.dir * 3 * s, P.hipY + 3 * s, P.shX - P.dir * 2 * s, P.shY + s];
  return {
    cfg, coatChain, scarfChain,
    reset(/** @type {number} */ x, /** @type {number} */ groundY, /** @type {any} */ state = {}) { const a = pin(solvePose(cfg, { ...state, x, groundY })); coatChain?.reset(a[0], a[1]); scarfChain?.reset(a[2], a[3]); shot = undefined; },
    update(/** @type {number} */ dt, /** @type {any} */ state) {
      const a = pin(solvePose(cfg, state)); if (state.shotIndex !== undefined && shot !== undefined && state.shotIndex !== shot) { coatChain?.reset(a[0], a[1]); scarfChain?.reset(a[2], a[3]); } shot = state.shotIndex;
      coatChain?.step(a[0], a[1], state.windX ?? 0, dt); scarfChain?.step(a[2], a[3], (state.windX ?? 0) * 1.15, dt);
    },
    draw(/** @type {any} */ r, /** @type {any} */ state) {
      const P = solvePose(cfg, state), { dir, t, hipX, hipY, shX, shY, headX, headY, legL } = P, tilt = state.headTilt ?? (P.work ? 0.35 : 0), b = r.batch.style({ z: state.z ?? Z.ACTOR, occ: 0, emis: 0 }), W = (/** @type {number} */ v) => Math.max(2, Math.round(v * s)), R = Math.round;
      coatChain?.draw(b, W(5), cfg.coat[0], cfg.coat[1], dir);
      P.feet.forEach((f, leg) => {
        const q = solveIK2(hipX, hipY + Math.sin(Math.PI * f.swing) * s, f.x, f.y, legL, legL, -dir), c0 = cfg.pants[leg ? 1 : 0], c1 = cfg.pants[leg ? 2 : 1]; limb(b, hipX, hipY, q.mx, q.my, W(4), c0, c1); limb(b, q.mx, q.my, q.ex, q.ey, W(3), c0, c1);
        const bw = Math.max(4, R(6 * s)), bh = W(3); b.rect(dir > 0 ? R(q.ex) - 1 : R(q.ex) - bw + 1, R(q.ey) - bh + 1, bw, bh, SLATE[0]);
      });
      // each arm goes with the leg of the other side
      const arm = (/** @type {number} */ side) => {
        const other = ((P.feet[side ? 0 : 1].x - hipX) * dir) / P.amp;
        if (P.walk || P.run) { const th = other * (P.run ? 0.9 : 0.5), fo = th + (P.run ? 1.45 : 0.25 + 0.2 * Math.max(0, other)), mx = shX + dir * Math.sin(th) * armL, my = shY + 2 * s + Math.cos(th) * armL; return { mx, my, ex: mx + dir * Math.sin(fo) * armL, ey: my + Math.cos(fo) * armL }; }
        const k = side ? 1 : -1, hx = P.work ? 14 + Math.sin(t * 5.2 + side) * 3 : P.pose === 'row' ? 13 + Math.sin(t * 2.6) * 5 : P.pose === 'drive' ? 14 + side : P.climb ? 9 : 3 + side, hy = P.work ? 11 + Math.cos(t * 5.2 + side) * 2 : P.pose === 'row' ? 10 + Math.cos(t * 2.6) * 3 : P.pose === 'drive' ? 7 : P.climb ? -6 + k * 5 * Math.cos((state.groundY ?? 0) / (12 * s) * Math.PI) : 21; return solveIK2(shX, shY + 2 * s, shX + dir * hx * s, shY + hy * s, armL, armL, dir);
      };
      const back = state.reachTarget ? solveIK2(shX, shY + 2 * s, state.reachTarget.x, state.reachTarget.y, armL, armL, dir) : arm(0);
      limb(b, shX, shY + 2 * s, back.mx, back.my, W(3), cfg.coat[0], cfg.coat[1]); limb(b, back.mx, back.my, back.ex, back.ey, W(3), cfg.coat[1], cfg.coat[2]); b.rect(R(back.ex) - 1, R(back.ey) - 1, W(3), W(3), cfg.skin[2]);
      b.line(R(hipX), R(hipY), R(shX), R(shY), Math.max(4, R(8 * s)), cfg.coat[1]).line(R(hipX) + dir * 2, R(hipY), R(shX) + dir * 2, R(shY), W(4), cfg.coat[2]); if (scarfChain) scarfChain.draw(b, W(2), cfg.scarf);
      const hx = R(headX), hy = R(headY), hw = Math.max(5, R(8 * s)), hh = Math.max(6, R(9 * s)); b.rect(hx - (hw >> 1), hy - (hh >> 1), hw, hh, cfg.skin[2]).rect(hx - (hw >> 1), hy - (hh >> 1) - 1, hw, W(3), cfg.hair).rect(hx + (dir > 0 ? 1 : -3), hy - 1 + R(tilt * 2), 2, 1, SLATE[0]);
      const aim = state.torch ? [shX + dir * 15 * s, shY + (7 + tilt * 9) * s] : state.frontTarget ? [state.frontTarget.x, state.frontTarget.y] : null, front = aim ? solveIK2(shX, shY + 2 * s, aim[0], aim[1], armL, armL, dir) : arm(1);
      limb(b, shX, shY + 2 * s, front.mx, front.my, W(4), cfg.coat[1], cfg.coat[2]); limb(b, front.mx, front.my, front.ex, front.ey, W(3), cfg.coat[2], cfg.coat[3]); b.rect(R(front.ex) - 1, R(front.ey) - 1, W(3), W(3), cfg.skin[3]);
      if (typeof state.holdItem === 'function') state.holdItem(r, R(back.ex), R(back.ey));
      const aimAngle = dir > 0 ? tilt * 0.7 : Math.PI - tilt * 0.7, torchX = front.ex + dir * 3 * s, torchY = front.ey;
      if (state.torch) r.addLight({ name: state.torchName ?? 'actor_ik_torch', x: torchX, y: torchY, color: state.torchColor ?? [1, 0.94, 0.8], intensity: state.torchIntensity ?? 2.2, radius: state.torchRadius ?? 235, kind: 'spot', dir: aimAngle, angle: 24, edge: 12, width: 4, scatter: 0.62, front: 8 });
      return { torchX, torchY, aimAngle, handX: back.ex, handY: back.ey, frontHandX: front.ex, frontHandY: front.ey, shX, shY, hipX, hipY, headX, headY, feet: P.feet };
    },
  };
}
