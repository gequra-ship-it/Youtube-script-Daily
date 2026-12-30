// @ts-check
// Non-Human Creature & Animal Kinematics for Miya's Exit Interview (Option B Foundation).
// Covers 10+ scripts featuring black dogs, goats, cattle, frozen snakes, parrots/crows, spiders, & hair/tentacles:
//   - drawQuadruped()  : verified zero-moonwalk 4-legged animal (dog, goat, cow, deer) using evalFootGait() + 2-bone IK
//   - drawWaveChain()  : organic undulating multi-segment chain (snake, giant hair, tentacle, cable)
//   - drawBird()       : flapping parrot / crow / owl with wing-beat physics & perch/flight modes

import { Z } from '../engine/pixelcore.js';
import { SLATE, TIMBER, BRONZE, PAPER, RED, GLOW } from './palette.js';
import { evalFootGait, solveIK2 } from './rig.js';

export const QUADRUPED_SPECIES = {
  dog:  { bodyW: 24, bodyH: 9, legL: 7, neckL: 6, col: [0x090b10, 0x131720, 0x202736], eye: GLOW[3] },
  goat: { bodyW: 22, bodyH: 10, legL: 7, neckL: 7, col: [0x3d3830, 0x696154, 0x998e7c], eye: PAPER[3] },
  cow:  { bodyW: 34, bodyH: 15, legL: 9, neckL: 7, col: [0x241d18, 0x45382e, 0x705c4d], eye: PAPER[2] },
};

// 1. Anatomically Verified Quadruped (4-leg diagonal trot using evalFootGait -> ZERO moonwalk!)
export function drawQuadruped(r, x, groundY, t, opts = {}) {
  const sp = QUADRUPED_SPECIES[opts.species ?? 'dog'] ?? QUADRUPED_SPECIES.dog;
  const dir = opts.dir ?? 1;
  const walking = Boolean(opts.walking);
  const scale = opts.scale ?? 1.0;
  const bw = Math.round(sp.bodyW * scale);
  const bh = Math.round(sp.bodyH * scale);
  const legL = sp.legL * scale;
  const stridePx = Math.round(38 * scale);

  const dist = dir >= 0 ? x : -x;
  const phase = walking ? (((dist % stridePx) + stridePx) % stridePx) / stridePx * Math.PI * 2 : 0;
  const bob = walking ? Math.abs(Math.cos(phase)) * 1.6 * scale : Math.sin(t * 2.2) * 0.4;
  const bodyY = groundY - legL * 1.85 - bob;

  const b = r.batch.style({ z: opts.z ?? Z.ACTOR, occ: 0 });
  // 4 legs with diagonal trot phase offsets (front-left/back-right together, front-right/back-left opposite)
  const legs = [
    { offX: -bw * 0.36, pOff: 0,           front: false, dark: true },
    { offX:  bw * 0.34, pOff: Math.PI,     front: true,  dark: true },
    { offX: -bw * 0.30, pOff: Math.PI,     front: false, dark: false },
    { offX:  bw * 0.38, pOff: 0,           front: true,  dark: false },
  ];
  for (const lg of legs) {
    const ax = x + lg.offX * dir;
    const ay = bodyY + bh * 0.25;
    let fx = ax;
    let fy = groundY;
    if (walking) {
      const g = evalFootGait(phase + lg.pOff, dir, 7 * scale, 4 * scale);
      fx = ax + g.stepX;
      fy = groundY - g.liftY;
    }
    const ik = solveIK2(ax, ay, fx, fy, legL, legL, lg.front ? -dir : dir);
    const c = lg.dark ? sp.col[0] : sp.col[1];
    b.line(Math.round(ax), Math.round(ay), Math.round(ik.mx), Math.round(ik.my), Math.max(2, Math.round(2.5 * scale)), c);
    b.line(Math.round(ik.mx), Math.round(ik.my), Math.round(ik.ex), Math.round(ik.ey), Math.max(1, Math.round(2 * scale)), c);
  }

  // Torso + Tail
  b.rect(Math.round(x - bw * 0.5), Math.round(bodyY - bh * 0.5), bw, bh, sp.col[1])
    .rect(Math.round(x - bw * 0.45), Math.round(bodyY - bh * 0.5), Math.round(bw * 0.9), Math.max(2, Math.round(bh * 0.3)), sp.col[2]);
  const tailX = Math.round(x - dir * bw * 0.5);
  const tailWag = Math.round(Math.sin(t * (walking ? 9 : 3.5)) * 3);
  b.line(tailX, Math.round(bodyY - bh * 0.2), tailX - dir * Math.round(7 * scale), Math.round(bodyY - bh * 0.5 + tailWag), Math.max(1, Math.round(2 * scale)), sp.col[1]);

  // Neck + Head + Ear + Eye
  const hx = Math.round(x + dir * (bw * 0.52 + sp.neckL * scale * 0.5));
  const hy = Math.round(bodyY - bh * 0.45);
  b.rect(hx - Math.round(4 * scale), hy - Math.round(4 * scale), Math.round(9 * scale), Math.round(7 * scale), sp.col[1])
    .rect(hx + (dir > 0 ? Math.round(3 * scale) : -Math.round(6 * scale)), hy - Math.round(2 * scale), Math.round(4 * scale), Math.round(4 * scale), sp.col[0]); // snout
  if (opts.glowEye) {
    r.batch.style({ z: Z.ACTOR - 0.02, occ: 0, emis: 170 }).rect(hx + dir * 2, hy - 2, 2, 2, opts.eyeColor ?? sp.eye);
  }
}

// 2. Organic Undulating Wave Chain (Frozen Snake, 1.6km Hair, Tentacle, Living Rope)
export function drawWaveChain(r, x0, y0, t, opts = {}) {
  const segs = opts.segments ?? 16;
  const segLen = opts.segLen ?? 5;
  const dir = opts.dir ?? 1;
  const amp = opts.amp ?? 4.5;
  const freq = opts.freq ?? 3.0;
  const waveLen = opts.waveLen ?? 0.45;
  const width = opts.width ?? 4;
  const colDark = opts.colDark ?? SLATE[0];
  const colLight = opts.colLight ?? SLATE[2];
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR, occ: 0, emis: opts.emis ?? 0 });

  let px = x0;
  let py = y0;
  for (let i = 1; i <= segs; i++) {
    const u = i / segs;
    const nx = x0 + dir * i * segLen;
    const ny = y0 + Math.sin(t * freq - i * waveLen) * amp * (0.35 + u * 0.65);
    const w = Math.max(1, Math.round(width * (1 - u * 0.55)));
    b.line(Math.round(px), Math.round(py), Math.round(nx), Math.round(ny), w, colDark);
    if (w > 2) b.line(Math.round(px), Math.round(py) - 1, Math.round(nx), Math.round(ny) - 1, Math.max(1, w - 2), colLight);
    px = nx;
    py = ny;
  }
}

// 3. Flapping Bird (Parrot / Crow / Owl — perched or flying)
export function drawBird(r, x, y, t, opts = {}) {
  const flying = opts.flying !== false;
  const dir = opts.dir ?? 1;
  const bodyCol = opts.color ?? SLATE[0];
  const accent = opts.accent ?? RED[2];
  const bx = Math.round(x);
  const by = Math.round(y + (flying ? Math.sin(t * 7.5) * 3 : 0));
  const b = r.batch.style({ z: opts.z ?? Z.ACTOR, occ: 0 });

  b.rect(bx - 4, by - 3, 8, 5, bodyCol)
    .rect(bx + dir * 3, by - 5, 4, 4, accent) // head
    .rect(bx + dir * 7, by - 4, 2, 2, BRONZE[4]); // beak

  if (flying) {
    const flap = Math.round(Math.sin(t * 15) * 7);
    b.line(bx - 1, by - 1, bx - dir * 8, by - 1 - flap, 2, bodyCol);
    b.line(bx + 1, by - 1, bx + dir * 6, by - 2 - Math.round(flap * 0.8), 2, accent);
  } else {
    // Perched folded wing + legs
    b.rect(bx - 3, by - 1, 6, 4, accent)
      .rect(bx - 1, by + 2, 1, 4, BRONZE[3])
      .rect(bx + 1, by + 2, 1, 4, BRONZE[3]);
  }
}
