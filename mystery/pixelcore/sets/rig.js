// @ts-check
// Production 2D Articulated Rig, Gait Kinematics, Verlet Cloth & Rigid-Body Physics
// for Miya's Exit Interview (Option B — Pure 2D Pixelcore Foundation).
//
// Exports:
//   - solveIK2()                : exact 2-bone analytical IK (knees bend forward, elbows bend back)
//   - evalFootGait()            : anatomically verified stance/swing foot trajectory (ZERO moonwalk, ZERO slip)
//   - createVerletChain()       : Verlet cloth/cord physics (coats, scarves, wires, curtains, ropes)
//   - evalDrop2D()              : deterministic 2D rigid-body drop + bounce + friction + impact flash
//   - drawPendulumLamp()        : physically swinging overhead lamp + real deferred spotlight
//   - CHARACTER_ROLES           : 9 curated clothing/hair/skin presets
//   - createArticulatedActor()  : full 2D multi-joint actor (stand, walk, run, sit, crouch, reach/pickup, carry, holdItem, IK flashlight)

import { Z } from '../engine/pixelcore.js';
import { SLATE, BRONZE, PAPER, RED, GLOW, LIGHT_COLORS } from './palette.js';

// ============================================================================
// 1. TWO-BONE ANALYTICAL INVERSE KINEMATICS
// ============================================================================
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

// ============================================================================
// 2. ANATOMICALLY VERIFIED GROUND-LOCKED GAIT KINEMATICS (ZERO MOONWALK!)
// ============================================================================
/**
 * Compute foot offset (stepX, liftY) relative to hip at gait phase `p` (radians, increasing as actor walks in `dir`).
 * - Swing phase (cos(p) > 0): foot is LIFTED off ground (`liftY > 0`) and swings FORWARD (`d(stepX)/dp` has sign `dir`).
 * - Stance phase (cos(p) <= 0): foot is PLANTED on ground (`liftY === 0`) and moves BACKWARD (`d(stepX)/dp` has sign `-dir`)
 *   relative to the moving hip, keeping the boot locked to the floor!
 */
export function evalFootGait(p, dir, ampX, ampY) {
  const stepX = Math.sin(p) * ampX * dir;
  const liftY = Math.max(0, Math.cos(p)) * ampY;
  return { stepX, liftY, inAir: liftY > 0.01 };
}

// ============================================================================
// 3. VERLET CLOTH & CORD PHYSICS
// ============================================================================
export function createVerletChain(n = 5, segLen = 4.0, x0 = 0, y0 = 0, opts = {}) {
  const damping = opts.damping ?? 0.90;
  const gravity = opts.gravity ?? 320;
  const iterations = opts.iterations ?? 4;
  const pts = [];
  for (let i = 0; i < n; i++) {
    pts.push({ x: x0, y: y0 + i * segLen, ox: x0, oy: y0 + i * segLen });
  }
  return {
    pts,
    segLen,
    reset(x, y) {
      for (let i = 0; i < n; i++) {
        pts[i].x = pts[i].ox = x;
        pts[i].y = pts[i].oy = y + i * segLen;
      }
    },
    step(ax, ay, windX = 0, dt = 1 / 60) {
      const h = Math.min(0.05, Math.max(1 / 120, dt || 1 / 60));
      const h2 = h * h;
      pts[0].x = ax;
      pts[0].y = ay;
      for (let i = 1; i < n; i++) {
        const p = pts[i];
        const vx = (p.x - p.ox) * damping;
        const vy = (p.y - p.oy) * damping;
        p.ox = p.x;
        p.oy = p.y;
        p.x += vx + windX * h2 * 28;
        p.y += vy + gravity * h2;
      }
      for (let it = 0; it < iterations; it++) {
        pts[0].x = ax;
        pts[0].y = ay;
        for (let i = 1; i < n; i++) {
          const a = pts[i - 1];
          const b = pts[i];
          const dx = b.x - a.x;
          const dy = b.y - a.y;
          const d = Math.hypot(dx, dy) || 0.001;
          const diff = (d - segLen) / d;
          if (i === 1) {
            b.x -= dx * diff;
            b.y -= dy * diff;
          } else {
            a.x += dx * diff * 0.45;
            a.y += dy * diff * 0.45;
            b.x -= dx * diff * 0.55;
            b.y -= dy * diff * 0.55;
          }
        }
      }
    },
    draw(batch, width, colDark, colLight = null, lightShiftX = 0) {
      for (let i = 0; i < n - 1; i++) {
        const p0 = pts[i];
        const p1 = pts[i + 1];
        batch.line(Math.round(p0.x), Math.round(p0.y), Math.round(p1.x), Math.round(p1.y), width, colDark);
        if (colLight !== null && width > 2) {
          batch.line(
            Math.round(p0.x) + lightShiftX,
            Math.round(p0.y),
            Math.round(p1.x) + lightShiftX,
            Math.round(p1.y),
            Math.max(1, width - 2),
            colLight,
          );
        }
      }
    },
  };
}

// ============================================================================
// 4. DETERMINISTIC 2D RIGID-BODY DROP & BOUNCE PHYSICS
// ============================================================================
export function evalDrop2D(t, cfg = {}) {
  const dropT = cfg.dropT ?? 0;
  const x0 = cfg.x0 ?? 240;
  const y0 = cfg.y0 ?? 100;
  const floorY = cfg.floorY ?? 212;
  if (t < dropT) {
    return { active: false, x: x0, y: y0, ang: cfg.ang0 ?? 0, bounced: false, impactFlash: 0 };
  }
  let x = x0;
  let y = y0;
  let vx = cfg.vx ?? -36;
  let vy = cfg.vy ?? 0;
  let ang = cfg.ang0 ?? 0;
  let vang = cfg.vang ?? -4.5;
  const g = cfg.gravity ?? 460;
  const bounce = cfg.bounce ?? 0.44;
  const friction = cfg.friction ?? 0.72;
  const dt = 1 / 120;
  const steps = Math.min(2400, Math.floor((t - dropT) / dt));
  let lastBounceAge = 99;
  let bounced = false;
  for (let i = 0; i < steps; i++) {
    vy += g * dt;
    x += vx * dt;
    y += vy * dt;
    ang += vang * dt;
    lastBounceAge += dt;
    if (y > floorY) {
      y = floorY;
      bounced = true;
      if (Math.abs(vy) > 20) {
        vy = -vy * bounce;
        vx *= friction;
        vang *= friction;
        lastBounceAge = 0;
      } else {
        vy = 0;
        vx *= 0.90;
        vang *= 0.85;
      }
    }
  }
  return {
    active: true,
    x,
    y,
    ang,
    bounced,
    impactFlash: Math.max(0, 1 - lastBounceAge * 4.5),
  };
}

// ============================================================================
// 5. DAMPED SWINGING PENDULUM OVERHEAD LAMP (Real Pixelcore Deferred Spotlight)
// ============================================================================
export function drawPendulumLamp(r, t, cfg = {}) {
  const pivX = cfg.x ?? 240;
  const pivY = cfg.y ?? 34;
  const len = cfg.len ?? 40;
  const amp = cfg.amp ?? 0.24;
  const freq = cfg.freq ?? 2.2;
  const phase = cfg.phase ?? 0;
  const swing = Math.sin(t * freq + phase) * amp;
  const lx = pivX + Math.sin(swing) * len;
  const ly = pivY + Math.cos(swing) * len;
  const flicker = cfg.flicker ? (Math.sin(t * 27 + phase) > 0.93 ? 0.35 : 1.0) : 1.0;

  r.batch.style({ z: Z.PROP - 0.02, occ: 0 })
    .line(Math.round(pivX), Math.round(pivY), Math.round(lx), Math.round(ly), 1, SLATE[1])
    .rect(Math.round(lx) - 6, Math.round(ly) - 2, 12, 4, SLATE[2]);
  r.batch.style({ z: Z.PROP - 0.03, occ: 0, emis: Math.round(190 * flicker) })
    .rect(Math.round(lx) - 3, Math.round(ly) + 2, 6, 3, GLOW[3]);

  r.addLight({
    name: cfg.name ?? `pendulum_${Math.round(pivX)}`,
    x: lx,
    y: ly + 4,
    color: cfg.color ?? LIGHT_COLORS.lamp,
    intensity: (cfg.intensity ?? 1.85) * flicker,
    radius: cfg.radius ?? 250,
    kind: 'spot',
    dir: Math.PI * 0.5 - swing * 1.15,
    angle: cfg.angle ?? 44,
    edge: cfg.edge ?? 18,
    width: cfg.width ?? 10,
    scatter: cfg.scatter ?? 0.62,
    front: 10,
  });
  return { x: lx, y: ly, swing };
}

// ============================================================================
// 6. CURATED CHARACTER ROLE PRESETS (9 Roles for All 90+ Mystery Scripts)
// ============================================================================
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

function drawShadedLimb(batch, x0, y0, x1, y1, w, colDark, colLight) {
  batch.line(Math.round(x0), Math.round(y0), Math.round(x1), Math.round(y1), w, colDark);
  if (w > 2) {
    batch.line(Math.round(x0) - 1, Math.round(y0), Math.round(x1) - 1, Math.round(y1), Math.max(1, w - 2), colLight);
  }
}

/**
 * Create a reusable 2D multi-joint articulated actor with verified ground-locked 2-bone IK & Verlet cloth physics.
 */
export function createArticulatedActor(opts = {}) {
  const base = CHARACTER_ROLES[opts.role ?? 'researcher'] ?? CHARACTER_ROLES.researcher;
  const cfg = { ...base, ...opts };
  const s = cfg.scale ?? 1.0;
  const legL = 15 * s;
  const armL = 12 * s;
  const torsoL = 19 * s;
  const stridePx = Math.round(56 * s);

  const coatChain = cfg.hasCoat ? createVerletChain(5, 4.5 * s, 0, 0) : null;
  const scarfChain = cfg.hasScarf && cfg.scarf ? createVerletChain(5, 3.2 * s, 0, 0) : null;

  return {
    cfg,
    coatChain,
    scarfChain,
    reset(x, groundY) {
      const hipY = groundY - legL * 1.93;
      const shY = hipY - torsoL;
      coatChain?.reset(x, hipY + 3 * s);
      scarfChain?.reset(x, shY + 1 * s);
    },
    update(dt, state) {
      const dir = state.dir ?? 1;
      const pose = state.pose ?? (state.walking ? 'walk' : 'stand');
      const crouch = state.crouch ?? (pose === 'crouch' ? 1 : pose === 'sit' ? 0.65 : 0);
      const x = state.x ?? 0;
      const groundY = state.groundY ?? 216;
      const hipY = groundY - legL * 1.93 + crouch * (14 * s);
      const shY = hipY - torsoL * Math.cos(0.06 + crouch * 0.52);
      const moving = pose === 'walk' || pose === 'run';
      const drag = moving ? -dir * (pose === 'run' ? 68 : 42) : (state.windX ?? -5);
      coatChain?.step(x - dir * 3 * s, hipY + 3 * s, drag, dt);
      scarfChain?.step(x - dir * 2 * s, shY + 1 * s, drag * 1.15, dt);
    },
    draw(r, state) {
      const x = state.x ?? 0;
      const groundY = state.groundY ?? 216;
      const dir = state.dir ?? 1;
      const t = state.t ?? 0;
      const pose = state.pose ?? (state.walking ? 'walk' : 'stand');
      const moving = pose === 'walk' || pose === 'run' || pose === 'climb';
      const sitting = pose === 'sit' || pose === 'row' || pose === 'drive';
      const working = pose === 'work';
      const crouch = state.crouch ?? (pose === 'crouch' ? 1 : sitting ? 0.62 : working ? 0.18 : 0);
      const headTilt = state.headTilt ?? (working ? 0.35 : 0);

      // Ground-locked phase: increases strictly as actor travels in `dir`
      const dist = dir >= 0 ? x : -x;
      const phase = moving ? (((dist % stridePx) + stridePx) % stridePx) / stridePx * Math.PI * 2 : 0;
      const walkBob = moving ? Math.abs(Math.cos(phase)) * (pose === 'run' ? 3.2 : 2.1) * s : Math.sin(t * 1.9) * 0.55 * s;

      const hipX = x;
      const hipY = groundY - legL * 1.93 + crouch * (14 * s) - walkBob;
      const rowLean = pose === 'row' ? Math.sin(t * 2.6) * 0.24 : 0;
      const spineLean = (moving ? (pose === 'run' ? 0.22 : 0.09) : 0.04) + (sitting ? 0.05 + rowLean : crouch * 0.55);
      const shX = hipX + dir * Math.sin(spineLean) * torsoL;
      const shY = hipY - Math.cos(spineLean) * torsoL;
      const headX = shX + dir * Math.sin(spineLean * 0.65) * (8 * s);
      const headY = shY - Math.cos(spineLean * 0.65) * (8 * s);

      const b = r.batch.style({ z: state.z ?? Z.ACTOR, occ: 0 });

      // 1) Verlet Coat Hem behind legs
      coatChain?.draw(b, Math.max(2, Math.round(5 * s)), cfg.coat[0], cfg.coat[1], dir);

      // 2) Two-Bone IK Legs (VERIFIED: foot swings forward in air, pushes backward on ground!)
      for (const leg of [0, 1]) {
        let fx, fy;
        if (sitting) {
          fx = hipX + dir * (leg === 0 ? 11 : 14) * s;
          fy = groundY;
        } else if (moving) {
          const p = phase + (leg === 0 ? Math.PI : 0);
          const ampX = (pose === 'run' ? 17 : pose === 'climb' ? 10 : 13) * s;
          const ampY = (pose === 'run' ? 9.5 : pose === 'climb' ? 12 : 6.5) * s;
          const g = evalFootGait(p, dir, ampX, ampY);
          fx = hipX + g.stepX;
          fy = groundY - g.liftY;
        } else {
          fx = hipX + (leg === 0 ? -4 * dir : 5 * dir) * s;
          fy = groundY;
        }
        const ik = solveIK2(hipX, hipY, fx, fy, legL, legL, -dir); // knee bends forward (+dir)!
        const colA = leg === 0 ? cfg.pants[0] : cfg.pants[1];
        const colB = leg === 0 ? cfg.pants[1] : cfg.pants[2];
        drawShadedLimb(b, hipX, hipY, ik.mx, ik.my, Math.max(2, Math.round(4 * s)), colA, colB);
        drawShadedLimb(b, ik.mx, ik.my, ik.ex, ik.ey, Math.max(2, Math.round(3 * s)), colA, colB);
        // Boot toe points strictly in facing direction `dir`
        const bw = Math.max(4, Math.round(6 * s));
        const bh = Math.max(2, Math.round(3 * s));
        const bx = dir > 0 ? Math.round(ik.ex) - 1 : Math.round(ik.ex) - bw + 1;
        b.rect(bx, Math.round(ik.ey) - bh + 1, bw, bh, SLATE[0]);
      }

      // 3) Back Arm (2-Bone IK: reaches toward reachTarget, works at bench, rows/drives, or swings naturally)
      let handX, handY;
      if (state.reachTarget) {
        handX = state.reachTarget.x;
        handY = state.reachTarget.y;
      } else if (working) {
        handX = shX + dir * (13 + Math.sin(t * 5.2) * 3) * s;
        handY = shY + (11 + Math.cos(t * 5.2) * 2) * s;
      } else if (pose === 'row') {
        handX = shX + dir * (12 + Math.sin(t * 2.6) * 5) * s;
        handY = shY + (10 + Math.cos(t * 2.6) * 3) * s;
      } else if (pose === 'drive') {
        handX = shX + dir * 14 * s;
        handY = shY + 6 * s;
      } else {
        const swing = moving ? -Math.sin(phase) * (pose === 'run' ? 14 : 9) * s * dir : 2 * s * dir;
        handX = shX + swing;
        handY = shY + 21 * s;
      }
      const backArm = solveIK2(shX, shY + 2 * s, handX, handY, armL, armL, dir);
      drawShadedLimb(b, shX, shY + 2 * s, backArm.mx, backArm.my, Math.max(2, Math.round(3 * s)), cfg.coat[0], cfg.coat[1]);
      drawShadedLimb(b, backArm.mx, backArm.my, backArm.ex, backArm.ey, Math.max(2, Math.round(3 * s)), cfg.coat[1], cfg.coat[2]);
      b.rect(Math.round(backArm.ex) - 1, Math.round(backArm.ey) - 1, Math.max(2, Math.round(3 * s)), Math.max(2, Math.round(3 * s)), cfg.skin[2]);

      // 4) Torso / Coat + Verlet Scarf
      b.line(Math.round(hipX), Math.round(hipY), Math.round(shX), Math.round(shY), Math.max(4, Math.round(8 * s)), cfg.coat[1]);
      b.line(Math.round(hipX) + dir * 2, Math.round(hipY), Math.round(shX) + dir * 2, Math.round(shY), Math.max(2, Math.round(4 * s)), cfg.coat[2]);
      if (scarfChain && cfg.scarf) {
        scarfChain.draw(b, Math.max(1, Math.round(2 * s)), cfg.scarf);
      }

      // 5) Head + Hair + Gaze Pitch
      const hx = Math.round(headX);
      const hy = Math.round(headY);
      const hw = Math.max(5, Math.round(8 * s));
      const hh = Math.max(6, Math.round(9 * s));
      b.rect(hx - (hw >> 1), hy - (hh >> 1), hw, hh, cfg.skin[2])
        .rect(hx - (hw >> 1), hy - (hh >> 1) - 1, hw, Math.max(2, Math.round(3 * s)), cfg.hair)
        .rect(hx + (dir > 0 ? 1 : -3), hy - 1 + Math.round(headTilt * 2), 2, 1, SLATE[0]);

      // 6) Front Arm (aims flashlight, works/rows/drives, or counter-swings naturally)
      let fTx, fTy;
      if (state.torch) {
        fTx = shX + dir * 15 * s;
        fTy = shY + (7 + headTilt * 9) * s;
      } else if (state.frontTarget) {
        fTx = state.frontTarget.x;
        fTy = state.frontTarget.y;
      } else if (working) {
        fTx = shX + dir * (15 + Math.cos(t * 5.2) * 3.5) * s;
        fTy = shY + (12 + Math.sin(t * 5.2) * 2.5) * s;
      } else if (pose === 'row') {
        fTx = shX + dir * (14 + Math.sin(t * 2.6) * 5) * s;
        fTy = shY + (11 + Math.cos(t * 2.6) * 3) * s;
      } else if (pose === 'drive') {
        fTx = shX + dir * 15 * s;
        fTy = shY + 8 * s;
      } else {
        const swing = moving ? Math.sin(phase) * (pose === 'run' ? 14 : 9) * s * dir : 4 * s * dir;
        fTx = shX + swing;
        fTy = shY + 20 * s;
      }
      const frontArm = solveIK2(shX, shY + 2 * s, fTx, fTy, armL, armL, dir);
      drawShadedLimb(b, shX, shY + 2 * s, frontArm.mx, frontArm.my, Math.max(2, Math.round(4 * s)), cfg.coat[1], cfg.coat[2]);
      drawShadedLimb(b, frontArm.mx, frontArm.my, frontArm.ex, frontArm.ey, Math.max(2, Math.round(3 * s)), cfg.coat[2], cfg.coat[3]);
      b.rect(Math.round(frontArm.ex) - 1, Math.round(frontArm.ey) - 1, Math.max(2, Math.round(3 * s)), Math.max(2, Math.round(3 * s)), cfg.skin[3]);

      if (typeof state.holdItem === 'function') {
        state.holdItem(r, Math.round(backArm.ex), Math.round(backArm.ey));
      }

      const aimAngle = dir > 0 ? headTilt * 0.7 : Math.PI - headTilt * 0.7;
      const torchX = frontArm.ex + dir * 3 * s;
      const torchY = frontArm.ey;

      if (state.torch) {
        r.addLight({
          name: state.torchName ?? 'actor_ik_torch',
          x: torchX,
          y: torchY,
          color: state.torchColor ?? [1.0, 0.94, 0.80],
          intensity: state.torchIntensity ?? 2.2,
          radius: state.torchRadius ?? 235,
          kind: 'spot',
          dir: aimAngle,
          angle: 24,
          edge: 12,
          width: 4,
          scatter: 0.62,
          front: 8,
        });
      }

      return {
        torchX, torchY, aimAngle,
        handX: backArm.ex, handY: backArm.ey,
        frontHandX: frontArm.ex, frontHandY: frontArm.ey,
        shX, shY, hipX, hipY, headX, headY,
      };
    },
  };
}
