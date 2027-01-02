# Places: space, light, moods

> Last change 2027-01-02. To USE a place, write `biome: { kind, layout?, mood? }` in `scene.js` (`docs/RUNTIME.md`); names and layouts: `node tools/check/kinds.mjs places`. This page is for building one (`pixelcore/sets/scene3d.js`, `places/*.js`).

A small projector paints the set (floor, walls, boxes, trees, sky) in true perspective into one layer, dot by dot; it paints again only when the camera has moved. Everything else is laid into the same depth.

## Moods
One hue family for walls and dark, one accent, one colour of light, the main lights it likes. Data: `places/moods.js`.

| mood | grade | walls, dark | light | accent | main light |
|---|---|---|---|---|---|
| navy | night | navy | amber or cold | of the layout | lamp, moon window, door, fire, television |
| bottle | e1960s | bottle green | cream | yellow | blinds, skylight, lamp |
| rust | forge | rust, brown | pale blue | blue | open door, street, skylight |
| violet | void | violet | rose | red | street, low lamps, skylight |
| rain | overcast | grey, by day | white | red | window, skylight |
| sepia | sepia | sepia, by day | late sun, teal lamps | teal | blinds, window, lamp |
| clinic | clinical | pale mint | white | red | lamp, skylight |
| ember | crimson | black red | fire | yellow | fire, low lamps, open door, street |
| ochre | e1960s | olive | sodium yellow | blue | street, torch, lamp |

- `filmMoods(n)` gives film n its main, second and relief; films n and n + 1 share none. `placeMood(kind, n, not)` picks one of the four that suit a place. One grade for a chapter.
- In the biome: `mood` for this place alone, `light: 'lamp' | 'blinds' | 'window' | 'street' | 'door' | 'low' | 'skylight' | 'torch'` for the main light, `time: 'day' | 'night'`, `weather: 'clear' | 'rain' | 'snow' | 'fog' | 'storm'`, `damage` and `lit` 0 to 1, `odd: false` (without the one thing that does not belong). Not every place knows each: see the head of its file.
- Floors are dry. Water only with `flood`, `wet`, `leak` or rain under the open sky.

## Where the places are
| file | places |
|---|---|
| `places/institution.js` | wards, laboratories, offices, archives, cells, control rooms |
| `places/settlement.js` | homes, inns, shops, church, school, theatre, museum, radio |
| `places/nature.js` | forest, farm, field, snow, mountain, desert, jungle, cave, swamp, graveyard, camp |
| `places/water.js` | harbour, ships, lake, rivers, bridge, beach, aquarium, sea bed, lighthouse |
| `places/works.js` | factory, warehouse, forge, ice house, tunnels, power station, stairs, highway, petrol station, railway, train and bus from inside, rooftop, space station, void. Outdoors the far wall takes its ends from `sp.span(Z, margin)`, never a fixed width |

## Building one
Metres: X right, Y up, Z away. The lead walks at Z = `space.lane`; there 1 m = `space.ppm` px. Nearer things at Z <= 0.85 lane, things behind him at Z >= 1.03 lane.

- **Rigs** (`RIGS.room(space, opts)` and so on): room corridor street hall yard shore deck tunnel stairwell openLand, each with options for size, walls, doors, windows, lamps (listed at each in `scene3d.js`). `end: false` leaves an inside open, `front: false` takes the dark near shapes away (do so when small animals walk there), `dress: false` leaves walls bare.
- **Parts**: `space.box wall floor ceiling slope sprite lamp sky ridge wire`. **KIT**: tree pine lampPost bed desk shelf rock crate barrel bollard house boat car signal bench lockers cart timber reeds dinghy. Floors, walls and skies never into `surface`.
- **Where things stand**: `space.laneAt(Z)` -> { y, scale, size, z }; `space.project(X, Y, Z, camX, camY)`; `space.X(px)`, `space.px(X)`. A `depth` in `scene.js` is Z = lane + depth.
- **Light**: lamps are baked with their shadows and also light people. `space.level(group, k)` dims a group, set it every frame from t.
- **Material**: `tone` body, `vary` how far odd units stand out, `marks` how many motifs, `joint` the line. Texture comes in patches, never as noise of your own.
- **A painted sprite** stays inside its canvas (`pb.w`, `pb.h`). What really ends in a wall at the edge says `pb.whole = true`.

## Check
`node tools/check/seam_check.mjs <kind>[/<layout>] --out <folder>` finds cut paintings and straight lines that nothing stands for. `verify_foundation.mjs --only seams` does all outdoor places, `--lab 1-12` draws chapters with them.
