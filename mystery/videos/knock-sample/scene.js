// @ts-check
// Miya's Exit Interview — Plan B (Pixelcore Local GPU) Reference Template
// Episode sample: "What Knocked Beneath Seventh Street" (videos/knock-sample)
// Continuous 3-screen world (1440x270 @ 480x270 viewport -> 1920x1080 exact 4x integer scale):
//   Zone 1 (x 0..460):    Seventh Street at 03:00 AM — rain, fence, warning beacon, tarp, tripod floodlight
//   Zone 2 (x 420..940):  Cold timber-shored trench — researcher w/ sweeping headlamp & tablet, curved brick culvert, brine reflections
//   Zone 3 (x 910..1440): Cracked concrete blast-cap, bent rebar, Callum's helmet-cam, vaulted limestone alcove & ornate bronze funicular car

import {
  Z, bakeOcclusion, shapeRect, shapePoly, shapeEllipse,
  formBevel, formRelief, formRound, formPlane, patternOf, paintSurface,
  createWind, createLife,
} from '../../pixelcore/engine/pixelcore.js';
import { createMarks } from '../../pixelcore/engine/marks.js';
import { falling } from '../../pixelcore/engine/marks/falling.js';
import { shed } from '../../pixelcore/engine/marks/shed.js';
import { createMedium } from '../../pixelcore/engine/medium.js';
import { cut } from '../../pixelcore/engine/medium/cut.js';
import { fall } from '../../pixelcore/engine/medium/fall.js';
import { createLobes } from '../../pixelcore/engine/lobes.js';
import { rise } from '../../pixelcore/engine/lobes/rise.js';
import { veil } from '../../pixelcore/engine/lobes/veil.js';
import { createThreads } from '../../pixelcore/engine/threads.js';
import { strung } from '../../pixelcore/engine/threads/strung.js';
import { createBody } from '../../pixelcore/engine/body.js';
import { onTwo } from '../../pixelcore/engine/body/onTwo.js';

import {
  SLATE, TIMBER, STONE, BRONZE, BRINE, TARP, RED, GLOW, MIST, RAIN, SALT, TAB_GLOW,
  LIGHT_COLORS, RESEARCHER_ROW,
} from '../../pixelcore/sets/palette.js';
import {
  paintStormClouds, paintCitySkyline, paintBrickRowhouses, paintCavernStrata,
} from '../../pixelcore/sets/backdrops.js';
import {
  boxOf, makeSurfacePainter, paintStreetSegment, paintStreetlamp,
  paintChainFence, paintBarricade, paintTarpScaffolding, paintTripodFloodlight,
  paintTimberShoring, paintCurvedCulvert,
} from '../../pixelcore/sets/props.js';
import { createMysteryFilm } from '../../pixelcore/sets/film.js';

// Normalized camera path (u in 0..1 automatically scales to exact Kokoro chapter duration!)
const CAMERA_KEYS = [
  { u: 0.00, x: 0,   y: 0 },
  { u: 0.13, x: 70,  y: 0 },
  { u: 0.35, x: 340, y: 0 },
  { u: 0.58, x: 560, y: 0 },
  { u: 0.80, x: 890, y: 0 },
  { u: 1.00, x: 960, y: 0 },
];

// Three-beat seismic knock envelope (relative to chapter progress u ~ 0.79..0.88)
function knockEnvelope(t, duration) {
  const beats = [0.79, 0.835, 0.88].map((u) => u * duration);
  let k = 0;
  for (const bt of beats) {
    const dt = t - bt;
    if (dt >= 0 && dt < 0.45) k = Math.max(k, Math.exp(-dt * 9.5) * Math.cos(dt * 36));
  }
  return k;
}

function paintSeventhStreet({ layers: L }, { stack, env, seed }) {
  const { bg2, bg1, surface: surf, fore: fg } = L;
  const putSurf = makeSurfacePainter(surf, seed);

  // 1. Far & Mid Parallax Planes
  paintStormClouds(bg2, stack, env);
  paintCitySkyline(bg2, stack, seed);
  const splitBg1 = Math.round(bg1.w * 0.62);
  paintBrickRowhouses(bg1, stack, seed, { x0: 0, x1: splitBg1 });
  paintCavernStrata(bg1, stack, 'bg1', seed + 9, { x0: splitBg1 - 24, x1: bg1.w });

  // 2. Zone 1 — Seventh Street at 03:00 AM
  paintStreetSegment(surf, putSurf);
  paintStreetlamp(surf, putSurf, { x: 64, topY: 46, groundY: 208, sign: true });
  paintChainFence(surf);
  paintBarricade(surf, putSurf);
  paintTarpScaffolding(surf, putSurf);
  paintTripodFloodlight(surf, { x: 342, headY: 120, groundY: 206, facing: 1 });

  // 3. Zone 2 — Timber-Shored Trench & Curved 19th-Century Brick Culvert
  paintTimberShoring(surf, putSurf);
  paintCurvedCulvert(surf, putSurf, { seed });

  // Trench props: equipment crate, seismic logger tripod, Callum's chisel & hard-hat ledge
  const crate = shapeRect(548, 214, 28, 19);
  putSurf(crate, formBevel(crate, { width: 2 }), SLATE, 3, 'panels', { cell: 9 }, { z: Z.PROP, occ: 180 });
  surf.brush({ z: Z.PROP - 0.005, occ: 0 }).rect(550, 220, 24, 2, BRONZE[3]);

  surf.brush({ z: Z.PROP, occ: 140 })
    .line(714, 212, 704, 233, SLATE[3], 1)
    .line(714, 212, 724, 233, SLATE[2], 1)
    .rect(708, 202, 13, 10, SLATE[3])
    .rect(710, 204, 9, 5, BRINE[1]);

  const ledge = shapeRect(844, 218, 106, 18);
  putSurf(ledge, formBevel(ledge, { width: 2 }), STONE, 3, 'courses', { cell: 8, bond: 'ashlar' }, { z: Z.SURFACE, occ: 200 });
  surf.brush({ z: Z.PROP - 0.01, occ: 120 })
    .rect(868, 214, 14, 3, STONE[4])
    .rect(892, 210, 12, 7, TARP[3])
    .rect(890, 216, 16, 2, TARP[4]);

  // 4. Zone 3 — Concrete Blast-Cap, Jagged Breach, Limestone Alcove & Ornate Bronze Funicular Car
  const blastLeft = shapePoly([
    [912, 12], [1034, 12], [1034, 72], [998, 92], [982, 126], [990, 168], [976, 204], [996, 226], [996, 270], [912, 270],
  ]);
  putSurf(blastLeft, formRelief({ shape: blastLeft, round: 6, bumps: [[0.06, 14], [0.14, 6]], seed: 301 }), STONE, 2, 'panels', { cell: 18 }, { z: Z.SURFACE - 0.01, occ: 230 });

  const blastTop = shapePoly([
    [1020, 0], [1440, 0], [1440, 68], [1370, 56], [1240, 50], [1110, 56], [1020, 74],
  ]);
  putSurf(blastTop, formBevel(blastTop, { width: 3 }), STONE, 2, 'panels', { cell: 16 }, { z: Z.SURFACE - 0.01, occ: 230 });

  const blastRight = shapeRect(1386, 52, 54, 218);
  putSurf(blastRight, formRelief({ shape: blastRight, round: 5, bumps: [[0.07, 10]], seed: 309 }), STONE, 2, 'courses', { cell: 11, bond: 'ashlar' }, { z: Z.SURFACE - 0.01, occ: 230 });

  // Hairline brine seepage seam + bent iron rebar casting shadows into the breach
  surf.brush({ z: Z.SURFACE - 0.015, occ: 0 })
    .line(948, 86, 945, 146, SLATE[0], 1)
    .line(945, 146, 949, 218, SLATE[0], 1)
    .line(949, 150, 951, 218, SALT[2], 1);

  surf.brush({ z: Z.PROP - 0.02, occ: 180 })
    .line(986, 102, 1014, 109, SLATE[3], 2)
    .line(980, 142, 1018, 136, SLATE[3], 2)
    .line(982, 184, 1012, 192, SLATE[2], 2);

  // Vaulted dry limestone alcove + stone ribs + inclined funicular rails
  const alcoveWall = shapeRect(990, 52, 400, 188);
  putSurf(alcoveWall, formRound({ box: boxOf(alcoveWall), of: 'cylinderX', bands: 4 }), STONE, 3, 'courses', { cell: 10, bond: 'ashlar' }, { z: Z.WALL, occ: 0 });
  for (const ax of [1046, 1140, 1234, 1328]) {
    const rib = shapeRect(ax, 54, 10, 180);
    putSurf(rib, formBevel(rib, { width: 2 }), STONE, 4, 'courses', { cell: 8 }, { z: Z.WALL - 0.02, occ: 60 });
  }

  const shaftFloor = shapePoly([[990, 224], [1082, 224], [1392, 256], [1392, 270], [990, 270]]);
  putSurf(shaftFloor, formPlane({ origin: [1082, 236], pitch: 52, horizon: 135 }), STONE, 2, 'courses', { cell: 9, bond: 'slabs' }, { z: Z.SURFACE, occ: 220 });
  surf.brush({ z: Z.WALL - 0.005, occ: 0 }).rect(1086, 222, 296, 36, SLATE[0]);
  surf.brush({ z: Z.SURFACE - 0.01, occ: 140 })
    .line(1042, 223, 1388, 244, SLATE[4], 3)
    .line(1042, 229, 1388, 250, BRONZE[2], 2);
  for (let rx = 1064; rx < 1378; rx += 18) {
    surf.rect(rx, Math.round(224 + ((rx - 1042) / 346) * 21), 5, 6, TIMBER[2]);
  }

  // Hero Prop: Ornate 19th-Century Bronze Funicular Car
  const chassis = shapePoly([[1100, 212], [1310, 224], [1310, 232], [1100, 220]]);
  putSurf(chassis, formBevel(chassis, { width: 1 }), SLATE, 2, 'panels', { cell: 10 }, { z: Z.PROP, occ: 200 });
  for (const [wx, wy] of [[1132, 224], [1166, 226], [1244, 231], [1278, 233]]) {
    const wh = shapeEllipse(wx, wy, 9, 9);
    putSurf(wh, formRound({ box: boxOf(wh), of: 'dome' }), BRONZE, 2, undefined, {}, { z: Z.PROP - 0.01, occ: 180 });
    surf.brush({ z: Z.PROP - 0.015, occ: 0 }).rect(wx - 2, wy - 2, 4, 4, SLATE[4]);
  }

  const carBody = shapeRect(1098, 108, 212, 108);
  putSurf(carBody, formBevel(carBody, { width: 3 }), BRONZE, 3, 'panels', { cell: 16 }, { z: Z.PROP - 0.02, occ: 210 });
  const carSkirt = shapeRect(1096, 174, 216, 42);
  putSurf(carSkirt, formBevel(carSkirt, { width: 2 }), BRONZE, 2, 'panels', { cell: 12 }, { z: Z.PROP - 0.03, occ: 210 });
  surf.brush({ z: Z.PROP - 0.035, occ: 0 }).rect(1096, 172, 216, 3, BRONZE[4]);
  for (let rx = 1104; rx < 1306; rx += 12) {
    surf.rect(rx, 178, 2, 2, BRONZE[4]);
    surf.rect(rx, 208, 2, 2, BRONZE[4]);
  }

  const carRoof = shapePoly([[1092, 108], [1106, 94], [1302, 94], [1316, 108]]);
  putSurf(carRoof, formRound({ box: boxOf(carRoof), of: 'cylinderX', bands: 4 }), BRONZE, 2, 'panels', { cell: 14 }, { z: Z.PROP - 0.03, occ: 210 });
  const cupola = shapeRect(1134, 84, 140, 12);
  putSurf(cupola, formBevel(cupola, { width: 2 }), BRONZE, 3, 'panels', { cell: 12 }, { z: Z.PROP - 0.035, occ: 200 });
  surf.brush({ z: Z.PROP - 0.04, occ: 0, emis: 110 });
  for (let cx = 1144; cx < 1264; cx += 22) surf.rect(cx, 88, 12, 4, GLOW[2]);
  surf.brush({ emis: 0 });

  // Open golden threshold door + 4 arched glowing windows + brass nose lanterns
  surf.brush({ z: Z.PROP - 0.038, occ: 0, emis: 122 }).rect(1110, 118, 34, 90, GLOW[2]);
  surf.brush({ z: Z.PROP - 0.039, occ: 0, emis: 130 }).rect(1116, 122, 22, 54, GLOW[3]);
  surf.brush({ z: Z.PROP - 0.042, occ: 0, emis: 0 }).rect(1110, 178, 34, 4, BRONZE[1]).rect(1126, 118, 2, 90, BRONZE[2]);

  for (let wi = 0; wi < 4; wi++) {
    const wx = 1156 + wi * 36;
    surf.brush({ z: Z.PROP - 0.036, occ: 0, emis: 0 }).rect(wx - 2, 118, 28, 50, BRONZE[1]);
    surf.brush({ z: Z.PROP - 0.04, occ: 0, emis: 122 })
      .rect(wx, 122, 24, 44, GLOW[2]).rect(wx + 3, 120, 18, 3, GLOW[2]).rect(wx + 4, 125, 16, 26, GLOW[3]);
    surf.brush({ z: Z.PROP - 0.043, occ: 0, emis: 0 })
      .rect(wx + 11, 120, 2, 46, BRONZE[1]).rect(wx, 140, 24, 2, BRONZE[1]);
  }
  for (const lx of [1092, 1310]) {
    surf.brush({ z: Z.PROP - 0.04, occ: 80 }).rect(lx, 112, 6, 12, BRONZE[2]);
    surf.brush({ z: Z.PROP - 0.045, occ: 0, emis: 132 }).rect(lx + 1, 115, 4, 6, GLOW[4]);
    surf.brush({ emis: 0 });
  }

  // Half-open iron blast seal door + Callum's dropped helmet-camera (tiny red REC dot on ledge)
  const sealDoor = shapeRect(1042, 76, 15, 148);
  putSurf(sealDoor, formBevel(sealDoor, { width: 2 }), SLATE, 2, 'panels', { cell: 14 }, { z: Z.PROP - 0.01, occ: 70 });
  const wheel = shapeEllipse(1050, 152, 6, 6);
  putSurf(wheel, formRound({ box: boxOf(wheel), of: 'dome' }), BRONZE, 3, undefined, {}, { z: Z.PROP - 0.02, occ: 70 });

  surf.brush({ z: Z.PROP - 0.025, occ: 0 }).rect(996, 219, 8, 5, SLATE[2]).rect(1003, 220, 2, 3, STONE[4]);
  surf.brush({ z: Z.PROP - 0.03, occ: 0, emis: 132 }).rect(998, 220, 2, 2, RED[3]);
  surf.brush({ emis: 0 });

  surf.brush({ z: Z.PROP - 0.01, occ: 80 })
    .line(1018, 52, 1134, 88, SLATE[4], 2)
    .line(1274, 88, 1392, 116, SLATE[3], 2);

  bakeOcclusion(surf, { reach: 4, contact: 0.45, crevice: 0.35 });

  // 5. Sparse foreground top corner overhangs (never occluding hero subjects)
  for (const [fx, fy, fw, fh] of [[548, 0, 18, 62], [1010, 0, 22, 58]]) {
    if (fx < fg.w) {
      const ps = shapeRect(fx, fy, fw, fh);
      paintSurface(fg, ps, formBevel(ps, { width: 2 }), {
        ramp: [0x06080d, 0x0d121a, 0x161d28, 0x222c3c],
        body: 1,
        pattern: patternOf('boards', { cell: 6, along: 'v', seed: fx }),
        wear: 0.2,
        occ: 0,
        seed: fx,
      }, { z: 0.22 });
    }
  }
}

await createMysteryFilm({
  width: 480,
  height: 270,
  worldW: 1440,
  worldH: 270,
  duration: 24,
  seed: 7114,
  cameraKeys: CAMERA_KEYS,
  paintWorld: paintSeventhStreet,
  setupScene({ app, stack, duration, seed, W, H, camera }) {
    const wind = createWind({ x: -16, gust: 14, seed });
    const life = createLife({ wind, view: [W, H], seed, layers: stack });

    const brine = life.add(createMedium({
      way: cut({
        edge: [468, 232, 512], depth: 38, swell: { high: 0.45 },
        clear: { tint: 'BRINE' }, net: { alpha: 0.14 }, mirror: { alpha: 0.46, depth: 56 },
      }),
      colors: BRINE,
    }));
    const drip1 = life.add(createMedium({ way: fall({ from: [534, 72, 2], onto: brine, rate: 2.2 }), colors: RAIN.slice(1), splash: 'ring' }));
    const drip2 = life.add(createMedium({ way: fall({ from: [792, 138, 2], onto: brine, rate: 1.4 }), colors: BRINE.slice(2), splash: 'ring' }));

    life.add(createMarks({
      go: falling({
        count: 155, speed: [240, 310], angle: 100, len: [6, 11], wind: 28,
        splash: 'crown', water: brine,
        zones: [{ box: [965, 0, 480, 270], alpha: 0.0 }, { box: [256, 62, 286, 168], alpha: 0.18 }],
      }),
      look: 'streak', colors: RAIN, alpha: 0.72, air: 'rain',
    }));

    life.add(createLobes({
      moves: rise({ from: [1190, 240], w: 130, len: 86, speed: 10, spread: 0.5, sway: 4 }),
      look: veil({ ramp: 'MIST' }),
      colors: [MIST[2], MIST[1], MIST[0]],
    }));

    life.add(createThreads({ held: strung({ from: [0, 48], to: [266, 58], sag: 16 }), colors: SLATE.slice(0, 4), wind: 0.5 }));
    life.add(createThreads({ held: strung({ from: [98, 178], to: [266, 190], sag: 12 }), colors: [TARP[2], TARP[3], TARP[4]], wind: 1.2 }));
    const bulbLine1 = life.add(createThreads({ held: strung({ from: [398, 66], to: [670, 82], sag: 18 }), colors: SLATE.slice(0, 4), wind: 0.35 }));
    const bulbLine2 = life.add(createThreads({ held: strung({ from: [670, 82], to: [942, 70], sag: 16 }), colors: SLATE.slice(0, 4), wind: 0.3 }));

    life.add(createMarks({
      go: shed({
        path: (t, out) => { out[0] = 1018 + Math.sin(t * 7.3) * 34; out[1] = 66 + Math.cos(t * 5.1) * 6; },
        rate: 10, life: 1.8, speed: [8, 22], gravity: 24,
      }),
      colors: [STONE[3], STONE[4], GLOW[2]],
      alpha: 0.85,
    }));

    const researcher = createBody({ built: onTwo(), row: RESEARCHER_ROW, size: 62 });
    researcher.heading = 0;
    const bulbPt1 = [0, 0], bulbPt2 = [0, 0];

    return {
      registerRamps: { BRINE, MIST },
      reset() { life.reset(); },
      update(dt, simT) {
        life.update(dt, camera);
        for (const d of [drip1, drip2]) {
          for (let i = 0; i < d.touched * 4; i += 4) brine.touch(d.touches[i], 232, 34, 2);
        }
        researcher.set('stand');
        researcher.pose.breath = Math.sin(simT * 1.45) * 1.2;
        researcher.pose.bow = 0.08;
        researcher.pose.nod = -0.06 + Math.sin(simT * 0.45) * 0.14;
        researcher.pose.hands = [11, 28, 7, 25];
        researcher.build();
      },
      render(r, t) {
        const kEnv = knockEnvelope(t, duration);
        if (Math.abs(kEnv) > 0.04) app.renderer.setScreenShake(Math.round(kEnv * 1.6), Math.round(kEnv * 1.1));
        else app.renderer.setScreenShake(0, 0);

        life.draw(r.batch, 0, r.camera);
        researcher.draw(r, 626, 232, Z.ACTOR, 'researcher');

        r.batch.style({ z: Z.ACTOR - 0.01, occ: 0, emis: 115 })
          .rect(636, 198, 7, 5, TAB_GLOW[2]).rect(637, 199, 5, 3, TAB_GLOW[3]);

        bulbLine1.at(0.52, bulbPt1);
        bulbLine2.at(0.48, bulbPt2);
        const bx1 = Math.round(bulbPt1[0]), by1 = Math.round(bulbPt1[1]);
        const bx2 = Math.round(bulbPt2[0]), by2 = Math.round(bulbPt2[1]);
        r.batch.style({ z: Z.PROP - 0.02, occ: 0, emis: 120 })
          .rect(bx1 - 1, by1 + 2, 3, 4, GLOW[3]).rect(bx2 - 1, by2 + 2, 3, 4, GLOW[3]);

        const ledBeat = t % 3.6;
        const ledOn = (ledBeat < 0.18) || (ledBeat > 0.45 && ledBeat < 0.63) || (ledBeat > 0.90 && ledBeat < 1.08);
        r.batch.style({ z: Z.PROP - 0.02, occ: 0, emis: ledOn ? 130 : 25 })
          .rect(712, 205, 3, 2, ledOn ? RED[3] : RED[0]);

        life.draw(r.batch, 1);
        life.drawFx(r.fx);
        life.lights(r);

        const cx = r.camera.x;
        if (cx < 540) {
          r.addLight({ name: 'streetlamp', x: 92, y: 56, color: LIGHT_COLORS.lamp, intensity: 1.32, radius: 215, kind: 'spot', dir: Math.PI * 0.5, angle: 34, edge: 14, width: 10, scatter: 0.72, front: 12 });
          r.addLight({ name: 'beacon', x: 118, y: 166, color: LIGHT_COLORS.red, intensity: 0.85 * (0.58 + 0.42 * Math.sin(t * 3.14)), radius: 84, kind: 'point', scatter: 0.45, gi: 0.4 });
          r.addLight({ name: 'floodlight', x: 350, y: 127, color: LIGHT_COLORS.brass, intensity: 1.55, radius: 285, kind: 'spot', dir: 0.44, angle: 22, edge: 10, width: 10, scatter: 0.86, front: 16 });
        }
        if (cx > 120 && cx < 980) {
          const dip = 1 - Math.min(0.28, Math.abs(kEnv) * 0.3);
          r.addLight({ name: 'bulb1', x: bx1, y: by1 + 5, color: LIGHT_COLORS.lamp, intensity: 1.05 * dip, radius: 150, kind: 'point', scatter: 0.5 });
          r.addLight({ name: 'bulb2', x: bx2, y: by2 + 5, color: LIGHT_COLORS.lamp, intensity: 1.0 * dip, radius: 146, kind: 'point', scatter: 0.48 });
          r.addLight({ name: 'headlamp', x: 633, y: 179, color: LIGHT_COLORS.head, intensity: 1.4, radius: 245, kind: 'spot', dir: -0.05 + Math.sin(t * 0.45) * 0.22, angle: 13, edge: 6, width: 4, scatter: 0.82, front: 18 });
          r.addLight({ name: 'tablet', x: 639, y: 200, color: LIGHT_COLORS.tab, intensity: 0.62, radius: 62, kind: 'point', soft: true, gi: 0.35 });
        }
        if (cx > 520) {
          const pulse = 1 + Math.sin(t * 1.1) * 0.04 + Math.abs(kEnv) * 0.14;
          r.addLight({ name: 'funicular_door_spill', x: 1108, y: 160, color: LIGHT_COLORS.brass, intensity: 1.65 * pulse, radius: 265, kind: 'spot', dir: Math.PI - 0.1, angle: 36, edge: 16, width: 28, scatter: 0.82, front: 24 });
          r.addLight({ name: 'funicular_cabin', x: 1212, y: 146, color: LIGHT_COLORS.brass, intensity: 1.38 * pulse, radius: 225, kind: 'point', scatter: 0.58 });
          r.addLight({ name: 'funicular_lantern_l', x: 1094, y: 118, color: LIGHT_COLORS.lamp, intensity: 0.88, radius: 95, kind: 'point', scatter: 0.45 });
          r.addLight({ name: 'shaft_glow', x: 1230, y: 246, color: LIGHT_COLORS.amber, intensity: 0.72 * pulse, radius: 155, kind: 'point', soft: true, scatter: 0.52 });
        }
      },
      inspect: () => ({ life: { ...life.stats } }),
      boxes: () => [
        { name: 'streetlamp', x: 64, y: 44, w: 36, h: 164 },
        { name: 'floodlight', x: 326, y: 118, w: 34, h: 88 },
        { name: 'researcher', x: 608, y: 170, w: 36, h: 62 },
        { name: 'funicular', x: 1092, y: 84, w: 226, h: 150 },
      ],
    };
  },
});
