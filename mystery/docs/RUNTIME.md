# Writing `scene.js`

> Last change 2027-01-02. An episode is data: `await runEpisode(EPISODE)`; `pixelcore/sets/episode.js` draws it. Names that may be used: `node tools/check/kinds.mjs`. Checked by `node tools/check/film_check.mjs videos/<slug>`. Look: `tools/art_spec.md`.

## An example
```js
import { runEpisode } from '../../pixelcore/sets/episode.js';

const EPISODE = {
  slug: 'she-asked-me-twice-if-i-was-up', seed: 40323,
  lead: 'woman',                               // role of the one it happens to; a chapter may name its own, or null
  mood: 7,                                     // number of the film, or { main, second, relief }
  chapters: {
    1: {
      biome: { kind: 'home_kitchen' }, worldW: 1440, paras: [1, 2],
      people: [{ id: 'ruth', role: 'woman', x: 560 }, { id: 'ed', role: 'man', x: 800, dir: 1, p: 2 }],
      objects: [{ id: 'fridge', kind: 'fridge', x: 330, depth: 1.4 }, { id: 'door', kind: 'door', x: 920, depth: 0.9 }],
      says: [
        { p: 1, words: 'listening to the fridge', f: 0.43, f1: 0.508, who: 'ruth', act: 'listen', on: 'fridge' },
        { p: 2, words: 'The whole door came in an inch', f: 0.899, f1: 1, thing: 'door' },
      ],
      rows: [
        { p: 1, type: 'truck', on: 'ruth', at: 'left3' },
        { p: 1, f: 0.37, type: 'hand', on: 'fridge', size: 'medium' },
        { p: 2, f: 0.899, beat: 'startle', who: 'ruth', threat: 'door', strength: 2, sound: 'knock_stone', emote: '!', physical: true },
      ],
    },
  },
};
await runEpisode(EPISODE);
```

## Chapter
| field | meaning |
|---|---|
| `paras` | first and last paragraph of the script |
| `biome` or `biomes: [..]` | `{ kind, layout?, mood?, time?, weather?, ... }`; several places never share a picture |
| `worldW`, `ground` | width of the world in px (960 to 1920), floor row |
| `people` | `{ id, role, x, dir?, pose?, gesture?, hold?, depth?, p?: n or [from, to], path?: [{ p, f?, x, act? }], enter?, exit?, stage? }` |
| `objects` | `{ id, kind, x, depth?, ... }`; x = middle, px on the lane of the lead |
| `actors`, `effects` | animals, vehicles / weather, things that are wrong, fire, falling bodies |
| `inserts` | close-ups `{ id, kind, ... }`, each in a picture of its own |
| `lights` | extra lamps; places bring theirs |
| `marks` | `{ name: [x, y] }` for what has no id. Everything with an id is a mark |
| `says`, `rows`, `emotes` | below |
| `mood`, `grade`, `lead`, `angles: false` | for this chapter only |
| `cover: ['lead', 'ed', ...]` | what the director may show where no row says anything. Without it he takes what stands in the place at that moment; an object whose `p` is over is never shown |
| `cold: '<mark>'` | what the first picture of the film shows; `false`: none |

- Time: `p` = paragraph of the whole script, `f` = share of it (0 to 1). `depth` = metres from the lane of the lead: + behind, - nearer.
- Places of one chapter: black between two of them only where the story goes somewhere else. Two that are one place (a street and the alley beside it): the same `joins: 'street'` on both, then always a hard cut. More than two dips in 30 s: a note of `film_check`.
- `EPISODE.objects`, `.effects`, `.actors`, `.biomes`: kinds of this film only. `EPISODE.motif: 'id'` = the thing that comes back (shown three times).

- `torch: true` on a person, or on a step of his path: a lit flashlight in the near hand, the beam goes to what the picture is about when it is before him (never steeper than about 17 degrees), else where he looks (`aimAt: [x, y]` or an id: there, until he walks on or turns round). With his back to the subject `film_check` notes it: turn him with `dir`. It gives a dark place its reading and its warm or cold counter light; a lamp more does not. A gesture that needs the near hand puts it out of the way: no gesture on the steps where the beam must be seen. `gesture: 'torch'` is the pose only, without light.

## Things and places of this film only
Put them in files of their own beside `scene.js` (example: `videos/what-knocked-beneath-seventh-street/`: `kit.js` helpers, `above.js`, `below.js`, `roles.js`).
- Thing: `{ size, ramps, paint?, draw?(r, t, o), mark?(o), lights? }`. Every colour that is drawn must stand in `ramps`; a wrong name of a ramp is `undefined` and drawn black.
- What must happen at a word: the page gets `&pt=` (start of each paragraph, s) and `&hits=` (`paragraph:second` of each beat) in `location.search`. Take the second from `hits`, else from `f`; the `f` of the thing and of the row must then be the same number.
- People inside things (in a tank, behind glass): `createPerson` of `sets/people.js`, so that they have the same dots. A new role needs a whole `look` (that of the role it is made from, `ROLES[x].look ?? LOOKS[x]`, plus the changes): with a half one the drawing never ends.
- Place: needs `sound: '<a known place>'`, else it has neither bed nor floor and `episode_check` stops. The size of the hero, and with it the metres of `depth`, come from the first place of the chapter: the same wall stands at another depth in another chapter.
- `worldW` + 480 for every insert: 8192 at most. A place is 480 px or wider.

## Rows: one line, one shot
`{ p, f?, type, on, size?, at?, dur?, angle?, pov? }`. Paragraphs without a row get their pictures from the runtime, so write only what matters.
- `type`: hold, drift, truck, push, hand, follow, pan, vertical, reveal, rack, insert, whip. `size`: wide, full, medium, close, insert, closeup. `at`: where it stands in the picture (`left3`, `right3`, ...).
- `angle`: low, high, door, level (shoulder is switched off). `pov: true`: seen by somebody who is not shown.
- A row longer than one shot stays with its subject or goes to what the sentence of that moment names (ids, kinds and roles of this chapter; other words for a thing: `called: ['bowl', 'dish']` on it). When neither can be seen another way, `film_check` prints "a filler" with the sentence: give that moment a row, or the thing an id.
- `reveal` begins behind a strip of dark at one edge, 72 px and gone in 0.4 s: a door frame where the place has a doorway, a wall's corner or a trunk outdoors, nothing in a hall. A place says it itself with `jamb: 'door' | 'wall' | 'trunk' | 'column' | false`.
- Insert `report_stamped`: `stamp: false` = no stamp, the lines are written by hand while one looks.
- Lengths, repeats of a framing, movement in a still and the share of near pictures are kept by the director and checked.

## Says: the picture shows what is said
`{ p, words, f, f1, who?, act?, on?, thing?, size? }`. From just before the words to their end, all that is named is in one picture and the person does it. `words` exactly as in the script. Without `who`, `act`, `on` and `thing`, they are read from the words; what is written wins; `act: false` = nothing is done.
- Acts that need something find it or fail: door (earDoor latch holdDoor backDoor), wall (earWall sitWall sitHug), table (lookUnder), a person (tend pullBack carryEnd drag; the other needs `pose: 'lie', bed: false`). `pose: 'sit', bed: false` = on the floor.
- `f`, `f1` = from where to where in the paragraph (`new_episode.py` writes them). Once the voice is made, the true seconds of `words` win. With neither, the picture is held for the whole paragraph.

## Beats
A row with `beat`, at the paragraph of the script's 비트 line; its moment comes from the voice (`&hits=`). Common: `who`, `threat`, `strength` 1 to 3, `sound`, `emote`.

**Scares** (`HITS` in `sets/blows.js`, 23). One film: at most two large, at least one small without a loud blow, one false alarm at most, at most one with an eye or part of a face; the kind must come out of this story, so write the name when the script says what comes.

| size | names |
|---|---|
| large | beds (ward, dormitory), quilt (somebody lies in bed), post (corridor, dark edge), windows (something huge outside), trunks (wood) |
| middle | hair (from above, indoors), backbend (a person who is wrong), glass_grown (mirror), beast (an animal of this story) |
| small | same_one (copies, staff), stands_up and herd (farm animals), coat_feet, chair_taken (power cut), all_doors, stern_down (boat) |
| sound only | knock_inside, dead_phone, steps_overhead |
| false alarm | crow, own_glass, colleague |
| the thing itself | struck: a door, hatch, window, gate, wall, lid, car, truck, boat is hit and stands crooked from then on |

`struck` is taken by itself when the words at the beat (its own `words:`, else the `says` within 0.15 of its f) name such a thing and say that it is hit, pushed, kicked, bursts, came in. The picture is of the thing and of whoever stands at it, not of a `who` in the next room. Without `hit` no scare comes that its paragraph does not speak of: steps only where steps are said, the phone only with a phone.

| beat | what happens |
|---|---|
| `startle` | quiet, camera dead, `who` and `threat` in one picture, `who` does not know → a hole in the sound → the hit → black → the reaction, small and whole, with its sign → at 3 the same place, empty → release |
| `dread` | the dark comes nearer. `wrong:` what only the viewer finds. `mode: 'rise'`: the camera stands, the threat approaches with stops |
| `reveal` | who sees it, then the thing out of the dark from behind a jamb. Two in a film get the whole form with a blow (strength 3, else the first between a quarter and half of the film); the others are small: the real sound, dry, after a silence |
| `relief` | wide, light comes back, a breath |
| `narrator` | a person `role: 'shadow', pose: 'narrate'`: somebody tells, black, far off; 12 s at most, 8 minutes apart, rarely |

- Startle options: `hit` (a scare by name: beds quilt post windows trunks hair backbend glass_grown beast same_one stands_up herd coat_feet chair_taken all_doors stern_down knock_inside dead_phone steps_overhead crow own_glass colleague struck; or only where it comes from: near behind there edge dark glass), `through: '<mark>'` (the door, glass, chair or cupboard it is about), `shape` (cut lunge tear black), `physical: true` (the only thing that shakes the picture), `react` (figure, none, id of an insert), `gone`, `appear`. Left out, the director chooses and never repeats itself soon. A scare that is named must have what it is about inside its picture, open to the eye and large enough (`min`, `least`, `places` of `HITS`), else the chapter stops and says what is possible; one that is not named gives way to the next. The boat needs somebody in it (`pose: 'row'` or `'sit'`), `all_doors` three doors. `film_check --read` measures every scare: under 250 changed dots is the error `scare not seen`. Pictures: `D:/Mystery-Work/qa/scares/ALL.png`, every place: `PAIRS.png`.
- All but `narrator` work without `who`: the place, the thing, the place without it.
- `f` of a blow is that of its 비트 line, to the third decimal (`new_episode.py` writes it): another one is another moment than the sound.
- The first picture of a film is its promise: threat or thing in the dark, moving within 3 s. `cold: false` turns it off.
- A door that was struck stays ajar; in the next chapter write `state: 'ajar', open: 0.42` on it.

## People
- The lead comes in, does things and goes (`sets/staging.js`). Nobody walks without a goal. `enter`, `exit`: left, right, false. Path steps `{ p, f, act, to, dur, pace }`, `pace`: crawl 14 (on hands and knees until the next step), slow 24, walk 48, fast 50, run 72 px/s; `speed` wins over it; another word stops the chapter.
- What he holds goes to the other hand, both hands, the strap (rifle) or the floor while a gesture needs the hand at his face. Gestures `aimRifle` (at the shoulder, turned to `aimAt`), `earHand` (the free hand at the ear).
- One look for a role and id in the whole film. Clothes and hold from `scripts/cast.json`. Without a role a person gets the lead's.
- Signs over heads: `emote` in a beat or path, or `emotes: [{ who, kind, p, f? }]`. One balloon at a time, a minute apart, not in near pictures.
- `role: 'shadow'`: a black figure, far off, wide pictures only, never named.
- `PORTRAITS` (big faces) is off in `episode.js`: a close-up of a person becomes the whole small figure, larger.

## Sound
Places, blows, signs, steps and doors bring their own (`film_check.mjs --cues out.json` lists them). A row may carry `cue: 'door_slam'`, a thing or effect `sound: 'name'`. The rest: `docs/guideline/09-audio.md`.

## A new kind
Tables are found by name: `PLACES` in `sets/places/*.js`, `THINGS` in `things/*.js`, `CLOSEUPS` in `closeups/*.js`, `*_ACTORS` and `*_EFFECTS` in the files of what moves. A name exists once. No `Math.random`, no `Date`: the same second always gives the same picture.

| table | entry |
|---|---|
| place | `{ outdoor, rig, grade?, paint(ctx, opts), lights?, movers?, marks?(opts) }` (`docs/SCENE3D.md`) |
| thing | `{ size: [w, h], paint(ctx, { x, y, seed, ... }), lights?, draw?(r, t, o), mark?, seatCm?, lie? }` x = middle, y = floor row |
| close-up | `{ paint(ctx, { x, ... }), draw?(r, t, o, shot), lights?, mark? }` x = left edge of its own 480 x 270 |
| actor, effect | `make(ctx, opts) -> { reset(), update(dt, t, shot, wind), draw(r, t, shot), lights?(r, t), at?(t) }` it stands itself in its lane (`laneOf` in `physics.js`) |
| sign | `{ dur, balloon, draw(r, { x, y, t, s, ... }) }` colours of `EMOTE_RAMPS` only |

After a new kind: `node tools/check/verify_foundation.mjs --write-lab`, then the whole `verify_foundation.mjs`.

## Who owns what in `pixelcore/sets/`
`episode` reads the data · `director` cuts and beats · `film` plays shots · `says`, `sight`, `angles`, `staging` what is shown, seen, from where, done · `scene3d` space, `places/` · `people`, `portraits/`, `motion` figures · `creatures vehicles weather anomalies physics horror blows emotes` · `palette` colours. The engine beside it (`pixelcore/engine/`) is never changed.
