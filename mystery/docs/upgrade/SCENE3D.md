# scene3d.js usage (owner DEPTH). API below is fixed; materials/rig options may still grow. (v1, before polishing)

WHAT IT IS. A software projector that draws the whole set (floor, walls, boxes, trees, sky) in real perspective into ONE engine
layer named `space` (parallax 1, world size). It redraws the part under the camera whenever the camera moved (a held shot costs nothing).
So every row of the floor and every object scrolls at its own true speed; no layer limit; side walls open and close as the camera trucks.
Everything else (people, props painted into `surface`/`fore`, fx, lamps) composites with it through the normal depth test.

## RUNTIME: five lines
```js
import { createSpace, spaceStack } from './scene3d.js';
const space = createSpace({ rig: 'street', worldW, worldH, ground, grade: 'night', seed, hero: 62 });   // camera preset of the rig; hero = px height of the protagonist
cfg.stack = spaceStack({ grade: 'night' });                   // use it in place of makeDeepStack: it has the `space` layer and the haze curve
paintWorld(ctx) { biome.paint({ ...ctx, space }); /* objects */ space.bake(ctx.layers.space); }   // bake LAST in the stage
onBaked({ renderer, layer }) { space.attach(renderer, layer('space')); }
render(r, t, shot) { space.render(r, { camX: shot.camX, camY: shot.camY, t, defocus: 0 }); space.lights(r, { camX, camY, t }); /* then people */ }
```
- `space.render(... defocus: 1)` = the same place strongly out of focus with bokeh discs: the backdrop of a closeup / insert. Everything is pushed behind z .62.
- `space.reflect(life)` once in setupScene -> kit or null: wet floor mirrors people; call `kit.stand(x, y, w, h, z)` per person, per frame.
- `space.level(group, k)`: dim/raise the baked light of lamps created with `group: 'name'` (blackout, flicker). Pure: set it every frame from t.

## Placing things (people, actors, effects, lights, marks with `depth`)
- metres: X right, Y up (0 = floor), Z away from the camera. Hero lane Z = `space.lane` ; there 1 m = `space.ppm` px and parallax is 1.
- `space.laneAt(Z)` -> { y, scale, parallax, size, z }: floor row (world px), scale against the hero lane, person height in px, engine depth for r.batch / body z.
- `space.project(X, Y, Z, camX, camY)` -> { x, y, scale, z } in WORLD px for r.batch / addLight (already holds the parallax of that camera).
- chapter x (px on the hero lane) <-> metres: `space.X(px)`, `space.px(X)`. CHAPTER `depth` = metres away from the hero lane: Z = space.lane + depth (negative = nearer).
- a walker in lane Z: `const q = space.project(X, 0, Z, camX, camY); person = createPerson({ role, size: laneAt(Z).size })`, feet at (q.x, q.y), z q.z.
- what stands NEARER than the hero must be at Z <= 0.85 * lane, what stands behind him at Z >= 1.03 * lane.

## WORLD: building a place
`RIGS.room | corridor | street | hall | yard | shore | deck | tunnel | stairwell | openLand (space, opts)`; then add to it. All in metres.
```js
space.box({ x, y?:0, z, w, h, d, mat, yaw?, top?: mat, decals?: {front:[..]} })     // x,z = middle of the footprint; faces have normals, light, contact shade and cast shadows
space.wall({ from: [X, Z], to: [X, Z], y0, y1, mat, holes: [{ at, y0, w, h, kind: 'door'|'window'|'gap' , depth: .25 }], decals: [...] })  // any heading; holes get jambs and show what is behind
space.floor({ poly: [[X,Z]...] | x0,x1,z0,z1, y?, mat, wet?: 0..1 })   space.ceiling({...})   space.slope({ a:[X,Y,Z], b, c, d, mat })
space.sprite({ x, y?, z, w, h, paint(pb, w, h, s) })   // any existing 2D painter drawn into its own PixelBuf of w x h px (s = px per metre), a billboard at depth z
space.lamp({ x, y, z, color: 'lamp', k, r, kind: 'bulb'|'down'|'tube'|'sun', group?, flicker?, fixture? })   // baked 3D light with shadows of boxes + the same lamp on people + a beam in the air
space.sky({ kind: 'grade'|..., moon?, stars?, clouds? })   space.ridge({ z, h, kind: 'hills'|'forest'|'city', mat, lit? })
decal: { kind: 'window'|'door'|'sign'|'screen'|'poster'|'pipe'|'vent'|'rect', u0, v0, u1, v1, lit?, mat? }   // on a wall or box face, u from its left end, v up
```
Do not paint floors, walls or skies into `surface`: leave it empty except hero-lane props.
