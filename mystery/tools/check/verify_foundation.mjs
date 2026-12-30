#!/usr/bin/env node
// @ts-check
// Automated Foundation QA Gate for Miya's Exit Interview (Pixelcore Option B):
//   1. Syntax checks all pixelcore/sets/*.js modules
//   2. Verifies anatomically correct walk gait (ZERO moonwalk: swing forward in air, stance backward on ground) for BOTH dir=+1 & dir=-1
//   3. Verifies 2-bone IK bone-length conservation & forward knee bend
//   4. Verifies Verlet cloth stability & deterministic 2D rigid-body drop physics
//   5. Verifies all 9 character roles, 6 biome builders, and 5 anomaly effect modules load cleanly

import assert from 'node:assert/strict';
import {
  solveIK2, evalFootGait, createVerletChain, evalDrop2D, CHARACTER_ROLES, createArticulatedActor,
} from '../../pixelcore/sets/rig.js';
import {
  BIOME_PALETTES, paintInstitutionalInterior, paintForestBiome, paintSnowMountainBiome,
  paintOceanShipBiome, paintAquariumLabBiome, paintControlRoomBiome,
} from '../../pixelcore/sets/biomes.js';
import {
  drawCognitoVoid, drawFloatingObjects, drawShadowElongation, drawSignalGlitch, drawBiolumGlow,
} from '../../pixelcore/sets/anomalies.js';
import { evalShot } from '../../pixelcore/sets/film.js';

// 1. Gait Kinematics & Zero-Moonwalk Proof (both dir = +1 right & dir = -1 left)
const eps = 1e-4;
for (const dir of [1, -1]) {
  let airForwardOk = 0;
  let groundBackwardOk = 0;
  for (let i = 0; i < 64; i++) {
    const p = (i / 64) * Math.PI * 2;
    const g0 = evalFootGait(p, dir, 13, 6.5);
    const g1 = evalFootGait(p + eps, dir, 13, 6.5);
    const velInDir = ((g1.stepX - g0.stepX) / eps) * dir;
    if (Math.abs(Math.cos(p)) < 0.08) continue; // skip exact lift-off/touchdown transition point
    if (g0.inAir) {
      assert.ok(velInDir > 0, `MOONWALK DETECTED (dir=${dir}, p=${p.toFixed(2)}): lifted foot moved backward (${velInDir.toFixed(2)})`);
      airForwardOk++;
    } else {
      assert.ok(velInDir < 0, `MOONWALK DETECTED (dir=${dir}, p=${p.toFixed(2)}): planted foot slid forward (${velInDir.toFixed(2)})`);
      groundBackwardOk++;
    }
  }
  assert.ok(airForwardOk > 20 && groundBackwardOk > 20, 'Insufficient gait coverage');
}

// 2. Two-Bone IK Bone Conservation & Forward Knee Bend
for (const dir of [1, -1]) {
  const L1 = 15, L2 = 15;
  const ik = solveIK2(100, 180, 100 + dir * 4, 206, L1, L2, -dir);
  const d1 = Math.hypot(ik.mx - 100, ik.my - 180);
  const d2 = Math.hypot(ik.ex - ik.mx, ik.ey - ik.my);
  assert.ok(Math.abs(d1 - L1) < 0.05, `Upper leg length drift: ${d1}`);
  assert.ok(Math.abs(d2 - L2) < 0.05, `Lower leg length drift: ${d2}`);
  assert.ok((ik.mx - 100) * dir > 0, `Knee bent backwards for dir=${dir}: kneeX=${ik.mx}`);
}

// 3. Verlet Cloth Stability & Deterministic Rigid-Body Drop
const vc = createVerletChain(5, 4.5, 100, 180);
for (let f = 0; f < 180; f++) {
  vc.step(100 + f * 0.4, 180, -40, 1 / 60);
}
for (const p of vc.pts) {
  assert.ok(Number.isFinite(p.x) && Number.isFinite(p.y), 'Verlet produced NaN');
}
const dropA = evalDrop2D(5.2, { dropT: 3.85, x0: 374, y0: 148, floorY: 211 });
const dropB = evalDrop2D(5.2, { dropT: 3.85, x0: 374, y0: 148, floorY: 211 });
assert.deepEqual(dropA, dropB, 'evalDrop2D is not deterministic');
assert.ok(dropA.bounced && dropA.y <= 211.01, 'Rigid-body drop failed to bounce on floor');

// 4. All 9 Character Roles, 6 Biomes, 5 Anomaly Primitives, & Film Smoothness
const roles = Object.keys(CHARACTER_ROLES);
assert.ok(roles.length >= 9, `Expected >=9 roles, got ${roles.length}`);
for (const role of roles) {
  const actor = createArticulatedActor({ role });
  actor.reset(100, 216);
  actor.update(1 / 60, { x: 102, groundY: 216, pose: 'walk', dir: 1 });
}
assert.equal(typeof paintInstitutionalInterior, 'function');
assert.equal(typeof paintForestBiome, 'function');
assert.equal(typeof paintSnowMountainBiome, 'function');
assert.equal(typeof paintOceanShipBiome, 'function');
assert.equal(typeof paintAquariumLabBiome, 'function');
assert.equal(typeof paintControlRoomBiome, 'function');
assert.ok(Object.keys(BIOME_PALETTES).length >= 10);
for (const fn of [drawCognitoVoid, drawFloatingObjects, drawShadowElongation, drawSignalGlitch, drawBiolumGlow]) {
  assert.equal(typeof fn, 'function');
}

// 5. Film.js Steady-Zoom & Single-Walk Regression Check
const shots = [
  { u0: 0.0, u1: 0.5, type: 'follow', x0: 0, y0: 0, actorX0: 100, actorX1: 600, speed: 20 },
  { u0: 0.5, u1: 0.75, type: 'horror', x0: 500, y0: 0, zoom: 1.0 },
  { u0: 0.75, u1: 1.0, type: 'horror', x0: 500, y0: 0, zoom: 2.0 },
];
let starts = 0, prevW = false;
for (let t = 0; t < 50; t += 0.5) {
  const st = evalShot(shots, t, 100, 480, 270, 1440, 270);
  if (st.walking && !prevW) starts++;
  prevW = st.walking;
  assert.equal(st.zoom, 1.0, 'follow shot zoomed during walk!');
}
assert.equal(starts, 1, `Expected 1 uninterrupted walk, got ${starts}`);
const zMid = evalShot(shots, 76.5, 100, 480, 270, 1440, 270).zoom;
assert.ok(zMid > 1.1 && zMid < 1.9, `Expected smooth eased zoom transition, got ${zMid}`);

console.log(`verify_foundation: ALL CHECKS PASSED (gait dir ±1 zero-moonwalk, 2-bone IK, Verlet, rigid-body drop, ${roles.length} roles, 6 biomes, 5 anomaly primitives, film.js smooth zoom)`);
