// @ts-check
// blows — WHAT ARRIVES AT A STARTLE. The picture before the blow is known by heart; then something in it is wrong, and it is wrong in its first frame. Twenty-two
// scares by name, drawn by hand in dots on a sheet (createPaper of horror.js), in the tones that the light of the room gives them (roomTones): no outline of light, no
// black cut-out, no whole face, nothing brighter than the lamp. In 2 to 4 pictures it is there, then it stands quite still. List and reasons: qa/scares/LIST.md; a sheet of all: qa/scares/ALL.png.
//
//   const hit = createHit({ kind, side, view: [cw, ch], who, tones, lamp, marks, … });     // once a shot
//   hit.draw(r, x0, y0, f);       // f: film frames since the blow, below 0 the quiet before it; x0 y0: the corner of the picture in world px
//
// A row names one (hit: 'beds'), or gets one: planHits chooses by place, strength, what threatens and what the film has used; fitHit then looks whether the place really has what
// it needs (beds, windows, a door), and another one comes where it has not. Named and not possible: an error that says what is.

import { Z } from '../engine/pixelcore.js';
import { materialId } from '../engine/gfx/material.js';
import { BACK, FRONT, SIDE, createPaper, createStill, hand, roomTones } from './horror.js';
import { MOODS } from './places/moods.js';

/** places by what they are */
const WARDS = ['ward', 'morgue', 'operating_room'], HALLS = ['corridor', 'archive', 'cell_block', 'office', 'museum_gallery', 'tunnel_sewer', 'train_car', 'control_room', 'interview_room', 'lab', 'cafeteria', 'space_station', 'power_station', 'factory', 'warehouse', 'stairs', 'radio_station', 'shop_store', 'department_store'],
  HOMES = ['bedroom', 'living_room', 'home_kitchen', 'inn', 'ship_cabin'], HIGH = ['ward', 'stairs', 'church_convent', 'theater_opera', 'warehouse', 'factory', 'operating_room', 'archive', 'museum_gallery', 'forge_workshop', 'ice_house'],
  WOODS = ['forest', 'swamp', 'jungle_island', 'canoe_river', 'river_bridge', 'graveyard', 'camp'], LAND = ['farm', 'field', 'forest', 'highway', 'snow', 'lab', 'mountain_pass', 'desert', 'swamp', 'beach', 'camp', 'graveyard', 'railway', 'gas_station'],
  WATERS = ['canoe_river', 'lake', 'river', 'harbour', 'beach', 'ocean_ship', 'swamp', 'river_bridge'], SEATS = ['interview_room', 'radio_station', 'theater_opera', 'church_convent', 'control_room', 'living_room', 'home_kitchen', 'bar_diner', 'cafeteria', 'office', 'school_classroom', 'inn', 'bedroom', 'museum_gallery', 'corridor', 'ward', 'ship_cabin', 'archive', 'bakery_kitchen', 'morgue'];

/**
 * @typedef {{ is: 'figure' | 'creature' | 'room' | 'sound' | 'alarm', size: 'large' | 'middle' | 'small', at: number[], about: string, places: string[] | null, needs?: RegExp, least?: number, brings?: { kind: string, places: string[] }, hold?: number, dim?: (f: number) => number, loud?: boolean, sound?: string,
 *   cues?: [number, string, number?][], look?: string, face?: boolean, apart?: string, hides?: boolean, mid?: boolean, min?: number[], high?: number, physical?: boolean, beast?: boolean | 'herd', boat?: boolean, near?: number, view?: string, then?: number, stays?: boolean, shake?: number[] }} Scare
 *   at: the film frame each picture stands from · places: null = everywhere · needs: a mark that must be in the picture, least: how many · brings: things put into the chapter when it has none, so that they are seen long before · hold: seconds from the blow to the end of its shot ·
 *   dim: light of the place by frame (1 as it was) · loud: false = no sting, and no black after it · face: eyes or part of a face, one in a film · apart: not with another of the same word in a film · hides: a picture through somebody's eyes, `who` is not in it ·
 *   beast: an animal of the chapter · boat: somebody in a boat · view: size of the picture (wide) · mid: what it is about stands in the middle of it, he at its edge · min: w h that a mark must have at least in the picture, whole · then: seconds after the blow when the picture goes near to the thing
 */
/** @type {Readonly<Record<string, Scare>>} */
/** what can be hit from the other side */
export const STRIKE = /^(door|hatch|window|gate|wall|shutter|lid|car|van|truck|jeep|pickup|bus|boat|canoe|rowboat|ferry|hull|tent|fence|cabin|shed|coffin|crate)\d*$|_(door|window|gate|hatch|car|truck|wall|lid)\d*$/i;
export const HITS = Object.freeze(/** @type {Record<string, Scare>} */ ({
  // large: one or two in a film
  beds: { is: 'figure', size: 'large', at: [0, 2, 4], places: ['ward', 'morgue', 'bedroom'], needs: /^bed|gurney|bunk|cot/i, min: [16, 14], face: true, about: 'somebody sits up under every sheet, and the one right before the lens turns to us: a mouth under cloth' },
  quilt: { is: 'creature', size: 'large', at: [0, 2, 4, 16], places: ['bedroom', 'inn', 'ward'], face: true, apart: 'fingers', hides: true, hold: 1.25, about: 'we lie in bed: three feet under the quilt; the third comes up to our chest and the hem lifts' },
  post: { is: 'figure', size: 'large', at: [0, 2, 4], places: null, face: true, about: 'the dark post at the edge of the picture has an ear, then a cheek, then an eye on us' },
  windows: { is: 'creature', size: 'large', at: [0, 3, 6], places: ['corridor', 'school_classroom', 'church_convent', 'home_kitchen', 'living_room', 'office', 'cafeteria', 'bakery_kitchen', 'bar_diner', 'interview_room', 'inn'], needs: /^window/i, near: 24, min: [40, 38], face: true, dim: (f) => (f < 0 ? 1 : 0.75), about: 'the moon goes out, skin stands behind the panes, and the windows open their eyes' },
  trunks: { is: 'creature', size: 'large', center: true, at: [0, 3, 6], places: WOODS, apart: 'hair', about: 'he stands between two trunks, and the trunks have knees; hair comes down behind him' },
  // middle
  hair: { is: 'figure', size: 'middle', at: [0, 2, 4], places: HIGH, face: true, apart: 'hair', about: 'hair from the upper edge, then a crown and one eye, upside down' },
  backbend: { is: 'figure', size: 'middle', at: [0, 12], places: [...HOMES.filter((k) => k !== 'ship_cabin'), 'ward'], face: true, hold: 1.5, about: 'he looks out with his back to us; his head falls over backwards, then he comes so, on hands and feet' },
  glass_grown: { is: 'figure', size: 'middle', at: [0, 3, 6], places: [...HOMES, 'theater_opera', 'department_store', 'bar_diner', 'ward', 'operating_room'], needs: /^mirror/i, min: [30, 60], mid: true, brings: { kind: 'mirror', places: [...HOMES, 'theater_opera', 'department_store', 'bar_diner'] }, apart: 'fingers', view: 'medium', about: 'the one in the mirror lifts the head first, then is a head taller; four fingers lie on the frame' },
  beast: { is: 'creature', size: 'middle', at: [0, 2, 4], places: null, beast: true, about: 'the animal itself, two or three times as large, cut by the edge of the picture, in the light of the room' },
  // small: a tenth of the picture or less
  same_one: { is: 'figure', size: 'small', at: [0, 3, 6], places: ['corridor', 'ward', 'church_convent', 'inn', 'office', 'cafeteria', 'lab', 'archive', 'interview_room', 'control_room', 'bar_diner', 'morgue'], needs: /^door/i, near: 20, min: [26, 70], mid: true, view: 'medium', hold: 1.7, about: 'the same head twice, then three times round one jamb, one above the other, all of them leaning out of the dark behind it' },
  stands_up: { is: 'creature', size: 'small', at: [0, 2, 4], places: LAND, beast: true, hold: 1.8, about: 'the animal looks at us, lifts its front legs, and stands upright like a man' },
  herd: { is: 'creature', size: 'small', at: [0, 10, 34], places: LAND.filter((k) => !/^(lab|railway|beach|highway|gas_station)$/.test(k)), beast: 'herd', view: 'full', apart: 'dark', dim: (f) => (f < 0 ? 1 : f < 10 ? 0 : 0.75), hold: 3.4, loud: false, sound: 'lights_out', about: 'the light goes and comes back: every head is turned to us; one in the back row is as tall as a man' },
  coat_feet: { is: 'figure', size: 'small', at: [0, 8], places: null, needs: /coat_rack|hazmat_rack|coat/i, mid: true, view: 'medium', min: [20, 50], brings: { kind: 'coat_rack', places: [...HOMES, 'office', 'school_classroom', 'interview_room', 'bar_diner', 'cafeteria', 'archive', 'radio_station', 'control_room', 'lab', 'corridor', 'bakery_kitchen'] }, apart: 'dark', dim: (f) => (f < 0 ? 1 : f < 8 ? 0 : 0.85), hold: 2.6, loud: false, sound: 'breath_behind', about: 'the lamp flickers off and on, and there are two bare feet under the coat on its hook' },
  chair_taken: { is: 'figure', size: 'small', at: [0, 26], places: SEATS, needs: /chair|stool|armchair/i, mid: true, view: 'medium', min: [16, 30], brings: { kind: 'chair', places: SEATS }, apart: 'dark', dim: (f) => (f < 0 ? 1 : f < 26 ? 0 : 0.75), hold: 3.3, loud: false, sound: 'lights_out', about: 'a power cut; when the lamp comes back, weaker, somebody sits on the empty chair with his back to us' },
  all_doors: { is: 'room', size: 'small', at: [0, 2, 4, 36], places: null, needs: /^(door|hatch)|_door$|lockers/i, least: 3, min: [20, 45], physical: true, then: 1.1, hold: 2.5, sound: 'door_slam', about: 'every door stands open at once, except the one beside him; then its handle goes down' },
  stern_down: { is: 'room', size: 'small', at: [0, 2, 4, 30], places: WATERS.filter((k) => !/^(ocean_ship|harbour|beach)$/.test(k)), boat: true, then: 1.25, hold: 2.9, sound: 'splash', about: 'the boat goes down at the stern, as if somebody had sat down in it; the empty seat is wet' },
  // sound alone, with one small wrong thing
  knock_inside: { is: 'sound', size: 'small', at: [0, 3, 6, 10, 15, 21], places: null, needs: /wardrobe|morgue_drawers|crate|grave|fridge|safe|ice_blocks|coffin|trunk|locker|cupboard|freezer|specimen_case/i, brings: { kind: 'wardrobe', places: ['bedroom', 'living_room', 'inn'] }, then: 0.02, hold: 2.1, loud: false, view: 'medium', mid: true, sound: 'knock_one', cues: [[-5.2, 'knock_one', 0.35], [-2.3, 'knock_one', 0.5]], about: 'three knocks from inside what holds nobody; at the third the padlock swings' },
  dead_phone: { is: 'sound', size: 'small', at: [0, 26], places: null, needs: /phone|switchboard|alarm_horn/i, then: 1.1, hold: 2.6, sound: 'phone_bell', cues: [[1.5, 'phone_bell', 0.7]], about: 'the phone rings; then we see that its cord is cut' },
  steps_overhead: { is: 'sound', size: 'small', at: [0, 3], dim: (f) => (f < 0 || f > 9 ? 1 : f < 5 ? 0.75 : 0.875), places: [...HOMES, 'church_convent', 'warehouse', 'mine_cave', 'tunnel_sewer', 'archive', 'office', 'stairs'], hold: 2, loud: false, sound: 'step_bare_wet', cues: [[-4.3, 'step_bare_wet', 0.5], [-3.5, 'step_bare_wet', 0.55], [-2.3, 'step_bare_wet', 0.6], [-1.2, 'step_bare_wet', 0.7]], about: 'steps above, dust falls at each, nearer; they stop above him, and his lamp sinks a little' },
  // a harmless end. Only by name: what it is belongs to the story
  crow: { is: 'alarm', size: 'small', at: [0, 2, 5, 8, 11, 14], places: null, loud: false, sound: 'jolt', hold: 2.4, about: 'a bird breaks out of what we were watching and is gone; two feathers' },
  own_glass: { is: 'alarm', size: 'small', at: [0, 26], places: null, needs: /^window|observation_window/i, near: 20, min: [30, 36], mid: true, view: 'medium', loud: false, sound: 'jolt', hold: 2.4, dim: (f) => (f < 0 ? 0.875 : f < 26 ? 0.625 : 1), about: 'somebody stands in the dark pane; the lamp goes on, and it is himself' },
  colleague: { is: 'alarm', size: 'small', at: [0, 2, 24], places: null, loud: false, sound: 'jolt', hold: 2.6, dim: (f) => (f < 0 ? 1 : f < 24 ? 0.75 : 1), about: 'a hand on his shoulder; then the light: a colleague with two cups' },
  struck: { is: 'room', size: 'small', at: [0, 2, 5, 9, 14], dim: (f) => (f < 0 ? 1 : f < 3 ? 0.75 : f < 6 ? 0.875 : 1), places: null, needs: STRIKE, mid: true, min: [20, 30], view: 'medium', physical: true, shake: [1, 2, 2], stays: true, hold: 2.4, sound: 'slam', about: 'the thing itself is hit: door, hatch, window, wall, lid, car, hull jumps in by an inch, its frame gives, and then it stands crooked' },
}));
/** how a blow may still be asked for by where it comes from: the first of these that the place has and the film has not used. ('glass': through a window or a door) */
export const STAGINGS = Object.freeze({
  near: ['beast', 'post', 'beds', 'trunks'], behind: ['same_one', 'hair', 'glass_grown', 'trunks', 'post'], there: ['stands_up', 'backbend', 'chair_taken', 'same_one', 'trunks', 'post'],
  edge: ['post', 'hair', 'quilt', 'trunks'], dark: ['chair_taken', 'herd', 'coat_feet'], glass: ['windows', 'all_doors', 'same_one', 'post'],
});
/** every word that `hit` takes */
export const HIT_NAMES = Object.freeze([...Object.keys(HITS), ...Object.keys(STAGINGS)]);
/** what a light, a middle and a hard blow may be, the best first */
export const SUITS = [
  ['coat_feet', 'chair_taken', 'herd', 'stands_up', 'stern_down', 'steps_overhead', 'knock_inside', 'same_one', 'all_doors', 'dead_phone', 'glass_grown', 'hair', 'post'],
  ['hair', 'glass_grown', 'stands_up', 'same_one', 'beast', 'backbend', 'all_doors', 'stern_down', 'dead_phone', 'steps_overhead', 'post', 'windows', 'trunks', 'chair_taken', 'coat_feet'],
  ['beds', 'windows', 'trunks', 'quilt', 'post', 'beast', 'backbend', 'hair', 'glass_grown', 'same_one', 'stands_up', 'all_doors'],
];
/** these are about somebody: they need `who` */
const WITH = new Set(['same_one', 'glass_grown', 'trunks', 'steps_overhead', 'colleague', 'own_glass']);
export const BEAST = /^(dog|hound|wolf|goat|sheep|cow|bull|horse|deer|doe|bear|cat|rats|spider|giant|fox)$/;
export const BOAT = /^(canoe|rowboat|ferry)$/;
const inPlace = (/** @type {string} */ kind, /** @type {Scare} */ H) => !H.places || H.places.includes(kind);
/** can it stand in such a place, for these people and animals? @param {string} name @param {{ kinds: string[], actors: any[], who?: string | null, threat?: string | null }} q */
function able(name, q) {
  const H = HITS[name]; if (!H || !q.kinds.some((k) => inPlace(k, H)) || (WITH.has(name) && !q.who)) return false;
  const beasts = q.actors.filter((a) => BEAST.test(a.kind));
  return !(H.beast && !(H.beast === 'herd' ? beasts.length >= 2 : beasts.some((a) => (a.id ?? a.kind) === q.threat))) && !(H.boat && !q.actors.some((a) => BOAT.test(a.kind)));
}
/**
 * Which scare can stand here at all, by what the chapter says of itself. @param {string} name
 * @param {{ kinds: string[], things: string[], actors: any[], who?: string | null, threat?: string | null }} q things: ids and kinds of all it has
 */
export function suits(name, q) { const H = HITS[name]; return able(name, q) && (!H.needs || q.kinds.some((k) => H.brings?.places.includes(k)) || q.things.filter((t) => /** @type {RegExp} */ (H.needs).test(t)).length >= (H.least ?? 1)); }
/** What a scare needs and the chapter has not (a chair, a coat rack) is put there, so that it has been seen long before. @param {any} C a chapter @param {(m: string) => void} warn */
export function bringHits(C, warn) {
  const objects = [...(C.objects ?? [])], kind = (C.biome ?? C.biomes?.[0])?.kind; let more = false;
  for (const r of C.rows ?? []) {
    const H = r.beat === 'startle' ? HITS[r.hit] : null; if (!H?.brings || !H.needs || !H.brings.places.includes(kind) || (C.biomes?.length ?? 1) > 1) continue;
    const me = (C.people ?? []).find((/** @type {any} */ q) => q.id === r.who), spot = (/** @type {any} */ c) => [...(c?.path ?? [])].filter((q) => q.x !== undefined && q.p + (q.f ?? 0) <= r.p + (r.f ?? 0)).pop()?.x ?? c?.x, x = spot(me) ?? 720, it = (C.people ?? []).find((/** @type {any} */ q) => q.id === r.threat)?.x ?? x + 1, W = C.worldW ?? 1440;
    if (objects.some((q) => /** @type {RegExp} */ (H.needs).test(q.kind) && Math.abs(q.x - x) < 300)) continue;
    // (and nobody stands before it at that moment)
    const folk = (C.people ?? []).filter((/** @type {any} */ q) => q.id !== r.who).map(spot).filter((/** @type {any} */ v) => v !== undefined), s = Math.sign(it - x) || 1, near = H.brings.kind === 'mirror', free = (/** @type {number} */ v) => v > 60 && v < W - 60 && !objects.some((q) => Math.abs(q.x - v) < 56) && (near || !folk.some((q) => Math.abs(q - v) < 54)), at = (near ? [48, -48, 56, -56, 66, -66] : [84, 110, -84, -110, 140, -140, 170, -170, 200, -200, 70, -70]).map((d) => Math.round(x + s * d)).find(free) ?? Math.round(x + s * (near ? 48 : 84));
    objects.push({ kind: H.brings.kind, id: `${H.brings.kind}_of_p${r.p}`.replace('.', '_'), x: at, depth: 0.5, ...(near ? { scale: 1.15 } : H.brings.kind === 'coat_rack' ? { state: 'one', coat: 'SAND' } : {}) }); r.through = objects[objects.length - 1].id; more = true; warn(`startle p${r.p}: a ${H.brings.kind} is put at x ${at} for "${r.hit}"`);
  }
  return more ? { ...C, objects } : C;
}
/** the words that say that something is hit, and those that an unasked scare must find in its paragraph: a sound of steps belongs to steps, and to nothing else */
const BLOWN = /\b(?:hit|struck|slam\w*|bang\w*|push\w*|shov\w*|kick\w*|pound\w*|knock\w*|burst\w*|broke|crack\w*|splinter\w*|(?:came|come|caved|bowed|bent|gave|flew|swung|blew) (?:in|open|off|way|inward)\w*|jump\w*|shook|rattl\w*|thump\w*|thud\w*|ramm?\w*|smash\w*|shatter\w*|buckl\w*|lean\w*|heav\w*|rock(?:ed|ing))\b/i,
  TOPIC = /** @type {Record<string, RegExp>} */ ({ steps_overhead: /\bsteps?\b|footstep|upstairs|overhead|ceiling|attic|above (?:us|me|him|her|them)/i, knock_inside: /\binside\b|from within|lid|wardrobe|closet|locker|drawer|crate|coffin|trunk|fridge/i, dead_phone: /phone|\brang\b|ringing|receiver|dial/i, all_doors: /\bdoors\b|every door/i, stern_down: /boat|canoe|stern|hull|raft|bow\b/i, coat_feet: /coat|jacket|\bfeet\b|shoes|boots/i, chair_taken: /chair|seat|stool/i, windows: /window|glass|pane/i, glass_grown: /mirror|window|glass|reflection/i }),
  BODY = /\b(?:faces?|eyes?|hands?|fingers?|mouth|hair|someone|somebody|man|woman|child|figure|shape|stood|standing|looking|looked)\b/i, WORDY = /** @type {Record<string, RegExp>} */ ({ door: /\bdoor|latch|hinge|\bbolt\b|doorframe|\bframe\b/i, window: /window|pane|glass/i, wall: /\bwalls?\b|plaster/i, car: /\bcar\b|windshield|hood|roof/i, truck: /truck|pickup|windshield/i, hatch: /hatch/i, boat: /boat|hull/i, canoe: /canoe|hull/i, gate: /\bgate/i });
const bareName = (/** @type {string} */ v) => v.replace(/\d+$/, '').split('_').pop()?.toLowerCase() ?? '';
/** the thing that is hit in the words at a beat, if they say so. @param {any} C @param {any} r @param {string[]} things @returns {{ text: string, thing: string | null, hit: boolean }} */
export function wordsAt(C, r, things) {
  const says = (C.says ?? []).filter((/** @type {any} */ q) => Math.floor(q.p) === Math.floor(r.p)).sort((/** @type {any} */ a, /** @type {any} */ b) => Math.abs((a.f ?? 0) - (r.f ?? 0)) - Math.abs((b.f ?? 0) - (r.f ?? 0))), here = says.filter((/** @type {any} */ q) => Math.abs((q.f ?? 0) - (r.f ?? 0)) <= 0.15), text = [r.words ?? '', ...says.map((/** @type {any} */ q) => q.words ?? '')].join(' . ');
  const kindOf = (/** @type {string} */ id) => (C.objects ?? []).concat(C.actors ?? []).find((/** @type {any} */ q) => (q.id ?? q.kind) === id)?.kind ?? id, hard = (/** @type {string | undefined} */ id) => (id && (STRIKE.test(id) || STRIKE.test(kindOf(id))) ? id : null), named = (/** @type {string} */ w) => things.find((n) => STRIKE.test(n) && (WORDY[bareName(n)] ?? new RegExp(`\\b${bareName(n)}`, 'i')).test(w));
  for (const q of [...(r.words ? [{ words: r.words }] : []), ...here]) { const w = q.words ?? '', thing = hard(q.thing) ?? hard(q.on) ?? named(w); if (thing && BLOWN.test(w)) return { text, thing, hit: true }; }
  return { text, thing: hard(r.through) ?? hard(r.threat) ?? null, hit: false };
}
/** the order in which a film would take them @param {string[]} names @param {string[]} used the film so far @param {{ seed: number, threat: string, k: number }} o */
function ranked(names, used, o) {
  const had = (/** @type {string} */ n) => used.lastIndexOf(n), same = (/** @type {'face' | 'apart'} */ key, /** @type {string} */ n) => HITS[n][key] && used.some((u) => u !== n && HITS[u]?.[key] === HITS[n][key]), last = HITS[used[used.length - 1]];
  // (a figure that threatens comes as a figure, an animal as an animal; what has eyes once in a film; not two of a kind running)
  const cost = (/** @type {string} */ n, /** @type {number} */ i) => (had(n) >= 0 ? 1000 + had(n) * 10 : 0) + (same('face', n) ? 300 : 0) + (same('apart', n) ? 300 : 0) + (last && last.is === HITS[n].is ? 12 : 0) + (o.threat && HITS[n].is === o.threat ? -20 : 0) + (i < 4 ? (i * 7 + o.seed * 5 + used.length * 3) % 9 : i * 3);
  return names.map((n, i) => ({ n, c: cost(n, i) })).sort((a, b) => a.c - b.c).map((q) => q.n);
}
/** what a chapter has for a scare, and its startles in their order @param {any} C @returns {{ kinds: string[], things: string[], actors: any[], rows: any[] }} */
function offers(C) {
  const all = [...(C.objects ?? []), ...(C.actors ?? [])], kinds = (C.biomes ?? [C.biome ?? { kind: 'ward' }]).map((/** @type {any} */ b) => b.kind);
  return { kinds, actors: C.actors ?? [], things: [...Object.keys(C.marks ?? {}), ...all.flatMap((/** @type {any} */ q) => [q.id ?? q.kind, ...(q.id ? [q.kind] : [])]), ...kinds.flatMap((/** @type {string} */ k) => HAS[k] ?? [])],
    rows: (C.rows ?? []).filter((/** @type {any} */ q) => q.beat === 'startle').sort((/** @type {any} */ a, /** @type {any} */ b) => a.p + (a.f ?? 0) - b.p - (b.f ?? 0)) };
}
/**
 * What arrives at every startle of a film, in its order. None twice as long as there is another. @param {Record<string, any>} chapters @param {number} seed
 * @returns {Map<any, { hit: string, through?: string, others?: string[] }>} by row; others: what comes if the place has not what it needs
 */
export function planHits(chapters, seed = 0) {
  const out = new Map(), used = /** @type {string[]} */ ([]), named = Object.values(chapters).flatMap((/** @type {any} */ C) => (C.rows ?? []).filter((/** @type {any} */ r) => r.beat === 'startle' && HITS[r.hit]).map((/** @type {any} */ r) => r.hit));
  /** (a place that can take nothing but the post, a street, keeps it: whoever has a choice takes another one) @type {Set<any>} */
  const bare = new Set(); for (const C of Object.values(chapters)) { const { kinds, things, actors, rows } = offers(C); for (const r of rows) if (!HITS[r.hit]) { const q = { kinds, things, actors, who: r.who ?? null, threat: r.threat }; if (SUITS.flat().every((n) => n === 'post' || !suits(n, q))) bare.add(r); } }
  for (const ch of Object.keys(chapters).map(Number).sort((a, b) => a - b)) {
    const C = chapters[ch], bays = new Set((C.inserts ?? []).map((/** @type {any} */ q) => q.id)), { kinds, things, actors, rows } = offers(C), way = things.find((n) => /^(window|door|glass|gate|hatch)/i.test(n));
    for (const r of rows) {
      if (HITS[r.hit]) { used.push(r.hit); continue; }
      const told = r.hit || r.shape ? null : wordsAt(C, r, things); if (!r.hit && (r.shape || (!r.threat && !told?.hit) || bays.has(r.threat))) continue;
      const k = Math.max(0, Math.min(2, Math.round(r.strength ?? 2) - 1)), who = r.who ?? null, threat = actors.some((/** @type {any} */ a) => (a.id ?? a.kind) === r.threat && BEAST.test(a.kind)) ? 'creature' : (C.people ?? []).some((/** @type {any} */ p) => p.id === r.threat) ? 'figure' : '', q = { kinds, things, actors, who, threat: r.threat };
      // (the words say what is hit: then that is the blow. And nothing comes that its paragraph knows nothing of)
      const blown = Boolean(told?.hit && suits('struck', q));
      const dead = !threat && (things.includes(r.threat) || actors.some((/** @type {any} */ a) => (a.id ?? a.kind) === r.threat && STRIKE.test(a.kind))), fits = (/** @type {string} */ n) => !told || ((HITS[n].is !== 'sound' || Boolean(TOPIC[n]?.test(told.text))) && (!dead || Boolean((TOPIC[n] ?? BODY).test(told.text)) || Boolean(HITS[n].is !== 'sound' && HITS[n].needs?.test(r.threat))));
      const asked = /** @type {any} */ (STAGINGS)[r.hit]; if (r.hit && !asked) continue;
      const ok = [...(asked ?? []), ...(asked ? [] : SUITS[k])].filter((n) => suits(n, q) && fits(n)), last = dead && told ? [...(told.thing ? ['struck'] : []), ...STAGINGS.near, ...SUITS.flat().filter((n) => !TOPIC[n])].filter((n) => suits(n, q)) : null, rest = [...SUITS[k], ...SUITS.flat()].filter((n, i, a) => a.indexOf(n) === i && !ok.includes(n) && suits(n, q) && fits(n)), past = [...used, ...named, ...(bare.size && !bare.has(r) ? ['post'] : [])];
      const order = [...(blown ? ['struck'] : []), ...ranked(ok, past, { seed, threat, k }), ...ranked(rest, past, { seed, threat, k }), ...(last ?? [])].filter((n, i, a) => a.indexOf(n) === i), first = (blown ? 'struck' : null) ?? order.find((n) => !past.includes(n)) ?? [...order].sort((a, b) => used.lastIndexOf(a) - used.lastIndexOf(b))[0] ?? 'post', through = r.through ?? (first === 'struck' ? told?.thing : undefined) ?? (HITS[first].needs?.test(r.threat ?? '') ? r.threat : undefined) ?? (asked && r.hit === 'glass' ? way : undefined);
      used.push(first); out.set(r, { hit: first, ...(through ? { through } : {}), others: order.filter((n) => n !== first) });
    }
  }
  return out;
}
/** what a place has without being told (doors and windows of its walls, its beds), by kind */
const HAS = /** @type {Record<string, string[]>} */ ({ ward: ['bed', 'door', 'door2', 'window'], corridor: ['door', 'door2', 'door3', 'bench'], cell_block: ['door', 'door2', 'door3', 'bed'], morgue: ['gurney', 'door', 'window'], bedroom: ['bed', 'window', 'door'], living_room: ['window', 'window2', 'sofa'], home_kitchen: ['window', 'fridge'], office: ['door', 'door2', 'window', 'window2'], archive: ['door', 'door2', 'window'], lab: ['door', 'door2'], cafeteria: ['door', 'door2', 'window'], control_room: ['door', 'door2', 'window'], interview_room: ['door', 'window'],
  school_classroom: ['window', 'window2', 'door', 'door2'], bakery_kitchen: ['window'], bar_diner: ['window', 'door', 'door2'], inn: ['door', 'door2', 'window'], train_car: ['door', 'door2', 'door3'], ship_cabin: ['window', 'window2', 'door'], operating_room: ['door', 'door2'], stairs: ['door', 'door2'], lighthouse: ['window'], harbour: ['window', 'door', 'door2'], beach: ['door', 'door2', 'window'] });
/**
 * The same once the place is laid out: is what it needs in the picture with who it comes for? Else the next one. `asked`: the row named it, then it must be possible.
 * @param {any} r the row @param {{ kinds: string[], actors: any[], asked: boolean, near: (re: RegExp, px: number) => { id: string, d: number }[], sees?: (name: string, id: string, plain: boolean) => boolean, seated?: boolean }} o sees: is enough of it inside the picture that the blow strikes, large and open to the eye (plain: whatever stands before it) · near: marks by name, the nearest first, within reach of one picture; px: as wide as this at least
 * @returns {any} the row with hit and through
 */
export function fitHit(r, o) {
  const fits = (/** @type {string} */ n) => {
    const H = HITS[n]; if (!H || !able(n, { kinds: o.kinds, actors: o.actors, who: r.who, threat: r.threat })) return null;
    if (H.boat && o.seated === false) return null;
    if (!H.needs) return r.through === undefined ? {} : { through: undefined };
    const list = o.near(H.needs, H.near ?? 0), first = list.find((q) => q.id === r.through), tried = [...(first ? [first] : []), ...list.filter((q) => q !== first)]; if (list.length < (H.least ?? 1)) return null;
    // (what the film puts there by name is taken even if something stands before a part of it)
    const own = tried.find((q) => !o.sees || o.sees(n, q.id, false)) ?? (o.asked ? tried.find((q) => o.sees?.(n, q.id, true)) : null); return own ? { through: own.id } : null;
  };
  const clean = (/** @type {any} */ q) => { const { others: _o, ...rest } = q; if (rest.through === undefined) delete rest.through; return rest; }, names = [r.hit, ...(o.asked ? [] : r.others ?? []), ...(o.asked ? [] : ['post'])];
  for (const n of names) { const q = fits(n); if (q) return clean({ ...r, hit: n, ...q }); }
  const H = HITS[r.hit], can = Object.keys(HITS).filter((n) => fits(n));
  throw new Error(`startle p${r.p}: hit "${r.hit}" cannot be here (${!o.kinds.some((k) => inPlace(k, H)) ? `it belongs to ${H.places?.join(' ')}` : H.beast && !(H.boat) ? 'no animal of the chapter threatens' : H.boat ? 'nobody sits in a boat (who: pose row or sit, at the place of the boat)' : H.needs ? `it needs ${H.least ?? 1} x ${H.needs.source} within one picture of who it is for` : 'it needs who'}). Possible here: ${can.join(' ')}`);
}

/** two eyes in a black figure (episode.js) */
export const EYES = 0xf0f4dc;
export const BLOW_RAMP = Object.freeze([0x040508, EYES]);

// ---- the light of a room ---------------------------------------------------------------------------------------------------------------
/** the dark of each mood, and its lamp where the place has none of its own */
const ROOM = /** @type {Record<string, [number, number, number?]>} */ ({ navy: [0x5a76aa, 0xa8d4e0], bottle: [0x5a8a80, 0xe8c07c], rust: [0x8a6e62, 0xf0b070], violet: [0x7868a4, 0xf0b094], rain: [0x84909c, 0xd8e4ee, 1.25], sepia: [0x96805c, 0xf0d09a, 1.25], clinic: [0x769896, 0xe6f6ee, 1.25], ember: [0x8c6068, 0xf49a60], ochre: [0x88845a, 0xf4cc6c] });
const rgb = (/** @type {number} */ c) => [c >> 16, (c >> 8) & 255, c & 255];
/** the two lights of a place: that of its mood and that of its lamp @param {string} mood @param {number[] | null} lamp 0..1 each */
export function lightOf(mood, lamp) {
  const [s, l, k] = ROOM[mood] ?? ROOM.navy; void MOODS; let q = rgb(l); if (lamp) { const top = Math.max(...lamp) || 1, w = lamp.map((v) => (Math.max(0, v) / top) ** 0.6 * 255); q = q.map((v, i) => v * 0.35 + w[i] * 0.65); }
  return { shade: rgb(s), lamp: q, k: k ?? 1 };
}
/** letters of a stuff: seven of them, black first @param {(t?: number, v?: number) => number[]} T @param {string} letters @param {number} [tint] @param {number} [v] */
const stuff = (T, letters, tint, v) => Object.fromEntries(T(tint, v).map((c, i) => [letters[i], c]));
const SKIN = 0xf0c8a4, LINEN = 0xf4f2ea, BLACK = 0x8a90a0;
/** K black … W the spot: cloth; 0 to 6 skin; hair and shadow are K A */
const common = (/** @type {any} */ T) => ({ ...stuff(T, 'KABCDEW', LINEN), ...stuff(T, '0123456', SKIN) });

// ---- the drawings ----------------------------------------------------------------------------------------------------------------------
/**
 * What a drawing knows. s: the side it comes from, 1 right · lit: the side its lamp is on · who: feet, height · P(w, h): an empty sheet · X(u): px from the left edge, mirrored with s ·
 * through, marks: what it needs, in px of the picture: x y of the middle, w h, floor, k (1 in the hero's lane), z · beasts: [{ id, kind, B dots, x, y, dir, z, h, threat }] · boat: { B, x, y, z }
 * @typedef {{ kind: string, s: number, lit: number, who: any, w: number, h: number, ground: number, P: (w: number, h: number) => any, X: (u: number) => number, T: any, G?: any, through: any, marks: any[], beasts: any[], boat: any, seed: number, z: number, still: (role: string, size: number) => any, mate: string, skin: number, place: string, outdoor: boolean }} Ctx
 * @typedef {{ p?: any, rects?: number[][], z: number, x?: number, y?: number, a?: number, raw?: boolean, mat?: number }} Layer      raw: colours of somebody, in the light of the place; a: only a shade
 */
/** the near bed: its sheet, and its foot of iron tube that stands before everything */
function nearBed(/** @type {any} */ S) {
  S.poly('B', [0, 226, 60, 222, 168, 222, 232, 230, 262, 270, 0, 270], null, 0.8).poly('C', [96, 223, 168, 222, 232, 230, 262, 270, 176, 270, 150, 240], null, 1).poly('D', [180, 224, 232, 230, 262, 270, 236, 270, 212, 240], null, 1);
  S.lock('A', [60, 225, 46, 270], 2, 7).lock('A', [128, 224, 136, 270], 2, 7);
}
/** the end of a trolley: one tube across, two posts */
const trolley = (/** @type {any} */ S) => S.box('K', 2, 236, 236, 8).box('C', 60, 236, 80, 2).box('D', 140, 236, 90, 2).box('K', 26, 244, 10, 26).box('C', 32, 246, 2, 22).box('K', 204, 244, 10, 26).box('D', 210, 246, 2, 22);
function rail(/** @type {any} */ S) {
  for (const x of [34, 64, 94, 124, 154, 184, 210]) { S.box('K', x, 232, 4, 38); if (x > 70) S.box('C', x + 2, 238 + (x % 5), 2, 24); }
  for (const y of [228, 257]) { S.box('K', 4, y, 232, 6); S.box('C', 60, y, 70, 2); S.box('D', 130, y, 102, 2); }
  for (const x of [0, 231]) { S.box('K', x, 216, 10, 54); S.box('C', x + 6, 220, 3, 50); S.poly('K', [x - 1, 210, x + 2, 206, x + 8, 206, x + 11, 210, x + 11, 216, x - 1, 216], null, 0); if (x) S.box('D', x + 6, 208, 3, 5); }
}
/** a large shape: its edge wanders as a hand lets it, so that nothing runs straight for more than 20 dots */
const cut = (/** @type {any} */ S, /** @type {any} */ c, /** @type {number[]} */ p, /** @type {any} */ over = null, amp = 1.6) => S.poly(c, p, over, amp, 10);
/** the near one under its sheet, k 0 it rises · 1 upright, bowed · 2 turned to us: no face, only the place where the cloth is sucked in. Lamp on the right */
function sheeted(/** @type {any} */ S, /** @type {number} */ k) {
  S.from(5);
  if (k === 0) { cut(S, 'B', [30, 262, 48, 214, 76, 184, 112, 170, 150, 178, 182, 208, 208, 262]); cut(S, 'C', [126, 172, 150, 178, 182, 208, 208, 262, 156, 262, 146, 214]); cut(S, 'A', [30, 262, 48, 214, 76, 184, 92, 178, 84, 210, 88, 262]); S.lock('A', [112, 176, 118, 262], 3, 9, null, 1).lock('D', [156, 184, 180, 210, 194, 236], 3, 3, null, 1); return; }
  const low = k === 1, T = (/** @type {number[]} */ ...p) => p.map((v, i) => (i & 1 ? v + (low ? (v < 150 ? 26 : 10) : 0) : v + (low && 0 ? 0 : 0)));
  // a round head, a little to one side; two shoulders, the left one lower; then cloth
  const all = T(120, 58, 138, 56, 151, 64, 158, 80, 159, 98, 154, 116, 150, 128, 162, 136, 180, 145, 194, 160, 202, 184, 206, 216, 216, 272, 44, 272, 52, 224, 60, 194, 70, 176, 88, 162, 100, 148, 103, 134, 98, 116, 97, 94, 102, 74);
  cut(S, 'B', all);
  // the night side is one piece with a hard edge, and deep in it a second one
  cut(S, 'A', T(120, 58, 126, 58, 112, 74, 112, 96, 106, 114, 114, 134, 104, 156, 108, 184, 92, 214, 98, 272, 44, 272, 52, 224, 60, 194, 70, 176, 88, 162, 100, 148, 103, 134, 98, 116, 97, 94, 102, 74)); cut(S, 'K', T(70, 178, 84, 176, 78, 204, 72, 232, 74, 272, 44, 272, 52, 224, 60, 194));
  // the side of the lamp, in two uneven pieces
  cut(S, 'C', T(138, 56, 151, 64, 158, 80, 159, 98, 153, 120, 144, 116, 146, 96, 138, 78)); cut(S, 'C', T(150, 130, 162, 136, 180, 145, 194, 160, 202, 184, 206, 216, 216, 272, 182, 272, 180, 226, 168, 190, 160, 160)); cut(S, 'D', T(172, 142, 182, 146, 194, 160, 202, 184, 206, 216, 212, 250, 200, 244, 196, 208, 186, 176));
  S.lock('E', T(150, 64, 157, 80, 158, 96), 3, 3, null, 1).lock('E', T(184, 148, 195, 162, 201, 182), 3, 3, null, 1);
  // five folds from the crown over the shoulders, no more
  for (const [a, w, c] of /** @type {[number[], number, string][]} */ ([[[140, 62, 144, 94, 150, 128, 176, 176, 188, 272], 5, 'B'], [[112, 130, 90, 176, 84, 272], 7, 'K'], [[126, 150, 128, 200, 134, 272], 8, 'A'], [[146, 140, 156, 196, 162, 272], 6, 'A'], [[118, 62, 108, 84, 104, 110], 4, 'K']])) S.lock(c, T(...a), 2, w, null, 1);
  if (low) { cut(S, 'C', T(122, 62, 142, 62, 152, 78, 150, 92, 134, 84, 124, 76)); S.chunk(2); return; }
  // one shallow dent, black in its middle, and the cloth drawn to it: on the plane that is turned to us and has the most light
  cut(S, 'C', T(118, 74, 138, 62, 152, 78, 157, 100, 150, 122, 140, 138, 122, 136, 112, 118, 112, 96)); cut(S, 'D', T(138, 62, 152, 70, 158, 84, 158, 100, 150, 94, 146, 80));
  for (const [a, w] of /** @type {[number[], number][]} */ ([[[129, 108, 122, 92, 120, 74], 11], [[134, 108, 145, 94, 150, 84], 9], [[127, 114, 116, 122, 108, 130], 10], [[131, 116, 133, 134, 130, 158], 12]])) S.lock('B', T(...a), w, 2, null, 1);
  cut(S, 'A', T(124, 102, 131, 99, 138, 103, 139, 112, 135, 120, 128, 121, 123, 113)); S.poly('K', T(127, 105, 134, 104, 136, 111, 133, 118, 128, 117, 126, 110), null, 0).lock('D', T(139, 104, 141, 112, 136, 122), 2, 2, null, 0);
  S.chunk(2); S.box('E', 138, 110, 2, 8);
}
/** who sits under a sheet, seen small, in single dots: a round head and what the cloth makes of shoulders; a black place where the mouth is. h: his height so, s: the side of the lamp @param {any} S */
function sitter(S, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ h, /** @type {number} */ s, n = 0) {
  const H2 = Math.round(h), W2 = (/** @type {number} */ v) => h * (v < 0.38 ? 0.19 * Math.sqrt(Math.max(0.12, 1 - ((v - 0.19) / 0.2) ** 2)) : v < 0.44 ? 0.13 : v < 0.62 ? 0.15 + (v - 0.44) * 0.85 : 0.3 + (v - 0.62) * 0.3), lean = ((n % 3) - 1) * 0.06 * h;
  for (let j = 0; j < H2; j++) { const v = j / H2, w = Math.max(1, Math.round(W2(v))), X = Math.round(x + lean * (1 - v)), Y = Math.round(y) - H2 + j; S.box('D', X - w, Y, w * 2, 1); S.box('C', s > 0 ? X - w : X + Math.round(w * 0.2), Y, Math.round(w * 0.8), 1); if (v > 0.5 && j % 5 < 3) S.box('A', X + Math.round(s * w * 0.1) - 1, Y, 1, 1); S.box(v < 0.36 || v > 0.46 ? 'E' : 'D', s > 0 ? X + w - (h > 24 ? 2 : 1) : X - w, Y, h > 24 ? 2 : 1, 1); }
  const q = h > 24 ? 3 : 2; S.box('K', Math.round(x + lean * 0.8) + (s > 0 ? 0 : -q) + (s > 0 ? 0 : 1), Math.round(y - h * 0.79), q, q + 1);
}
/** a point of a line [x, y, …] at u 0..1 @param {number[]} p @param {number} u */
const on = (p, u) => { const n = p.length / 2 - 1, k = Math.min(n - 1, Math.floor(u * n)), f = u * n - k; return [p[2 * k] + (p[2 * k + 2] - p[2 * k]) * f, p[2 * k + 1] + (p[2 * k + 3] - p[2 * k + 1]) * f]; };
/** how high the crest of a line of points is at x @param {number[]} p @param {number} x */
const crestAt = (p, x) => { for (let i = 0; i + 3 < p.length; i += 2) if (x >= p[i] && x < p[i + 2]) return p[i + 1] + ((p[i + 3] - p[i + 1]) * (x - p[i])) / (p[i + 2] - p[i] || 1); return 270; };
/** A quilt: large flat patches of two cloths, each row pushed a little to one side, half of the seams worn away. tone(x, y, d) 0..3, d: dots under the crest @param {any} S @param {number[]} top its crest, from left to right @param {number[]} low back along its lower edge @param {number} cx */
function quilt(S, top, low, cx, /** @type {number} */ pw, /** @type {number} */ ph, /** @type {(x: number, y: number, d: number) => number} */ tone) {
  cut(S, 'b', [...top, ...low]); const code = 98, cell = (/** @type {number} */ x, /** @type {number} */ y) => { const r = Math.floor((y - crestAt(top, x) * 0.42) / ph), j = Math.floor(hand(r, 3, 5) * 9) * 2 + (Math.floor(y / 14) % 3) * 2; return [Math.floor((x - cx + j) / pw), r]; };
  const mine = []; for (let y = 0; y < 270; y += 2) for (let x = 0; x < 480; x += 2) if (S.get(x, y) === code) mine.push(x, y);
  for (let i = 0; i < mine.length; i += 2) {
    const x = mine[i], y = mine[i + 1], [a, b] = cell(x, y), [a1] = cell(x + 2, y), [, b2] = cell(x, y + 2), d = y - crestAt(top, x); let t = Math.max(0, Math.min(3, Math.round(tone(x, y, d)))); const seam = (a1 !== a && hand(a, b, 11) < 0.5) || (b2 !== b && hand(a, b, 12) < 0.5); if (seam) t -= 1;
    S.box(t < 0 ? 'K' : ((a + b) % 2 ? 'mnop' : 'abcd')[t], x, y, 2, 2);
  }
}
/** its edge against the lamp from x0 to x1, two dots, worn through in some places */
function crest(/** @type {any} */ S, /** @type {number[]} */ top, /** @type {number} */ x0, /** @type {number} */ x1) { for (let x = x0; x < x1; x += 2) { const g = Math.floor((x - x0) / 14); if (hand(g, 9, 3) < 0.26) continue; const y = Math.round(crestAt(top, x) / 2) * 2, m = (x - x0) / (x1 - x0); S.box(m > 0.3 && m < 0.62 ? 'z' : 'y', x, y, 2, 2); } }
/** a foot under a cover: a narrow heel, a broad end where the toes are, tipped to one side */
const FOOT = (/** @type {number} */ x, /** @type {number} */ l, h = 40) => [x - 15, 216, x - 9 + l * 0.3, 216 - h * 0.34, x - 12 + l, 216 - h * 0.72, x - 11 + l, 216 - h * 0.92, x - 4 + l, 216 - h, x + 5 + l, 216 - h * 0.97, x + 12 + l, 216 - h * 0.84, x + 12 + l, 216 - h * 0.64, x + 8 + l * 0.3, 216 - h * 0.32, x + 15, 216];
/** the bed from its pillow: the iron at its end, the cover, and two feet. Or three: the third apart, and turned the other way */
const FEET = [[196, -5, 40], [236, 6, 42], [322, -9, 34]];
function bedOf(/** @type {any} */ S, /** @type {number} */ feet) {
  for (const y of [166, 188]) S.box('K', 92, y, 300, 6).box('A', 92, y, 300, 2).box('B', 236, y, 92, 2); for (const x of [88, 388]) S.box('K', x, 154, 8, 90).box('B', x + 4, 158, 2, 60); for (let x = 122; x < 380; x += 34) S.box('K', x, 170, 4, 48);
  const F = FEET.slice(0, feet), top = [0, 262, 44, 240, 96, 224, 150, 217, ...F.flatMap(([x, l, h]) => FOOT(x, l, h)), 362, 219, 420, 228, 480, 258];
  // (heights along a line that turns back on itself at the heels: the crest goes straight through there)
  const line = [0, 262, 44, 240, 96, 224, 150, 217, 181, 216, ...F.flatMap(([x, l, h]) => [x - 12 + l, 216 - h * 0.9, x + 12 + l, 216 - h * 0.86, x + 15 + Math.max(0, l), 216]), 362, 219, 420, 228, 480, 258];
  cut(S, 'b', [...top, 480, 272, 0, 272], null, 1); quilt(S, line, [480, 272, 0, 272], 214, 56, 26, (x, _y, d) => (d < 20 ? 2 : 1) - (x < 120 || x > 400 ? 1 : 0));
  for (const [x, l, h] of F) { cut(S, 'c', FOOT(x, l, h), null, 0.8); S.poly('d', [x - 10 + l, 216 - h * 0.9, x - 4 + l, 216 - h, x + 5 + l, 216 - h * 0.97, x + 6 + l, 216 - h * 0.72, x - 8 + l, 216 - h * 0.66], null, 1).poly('a', [x + 6 + l, 216 - h * 0.95, x + 12 + l, 216 - h * 0.84, x + 12 + l, 216 - h * 0.64, x + 8 + l * 0.3, 216 - h * 0.32, x + 15, 216, x + 22, 236, x + 6, 226, x + 3 + l * 0.4, 216 - h * 0.4], null, 1); crest(S, [x - 11 + l, 216 - h * 0.92, x - 4 + l, 216 - h, x + 5 + l, 216 - h * 0.97], x - 11 + l, x + 5 + l); }
  S.poly('K', [208, 218, 217, 200, 224, 218, 220, 236, 214, 236], null, 1).chunk(2);
}
/** four fingers over the hem, of unequal length, in two tones @param {any} S @param {number[][]} q x, y of the hem, length, lean */
const grip = (S, q) => { for (const [x, y, l, d] of q) { S.stroke('1', [x, y + 4, 8, x + d, y - l + 2, 8]); S.stroke('3', [x + 1, y - 1, 6, x + d + 1, y - l + 2, 6]); S.box('4', x + d, y - l + 2, 3, Math.round(l * 0.4)); S.box('1', x - 3, y - Math.round(l * 0.42), 8, 2); } };
/** crest and hem of what comes up under it: lopsided, with a slack fold */
const HUMP = [[[150, 236, 178, 212, 196, 186, 214, 180, 232, 150, 258, 138, 284, 146, 306, 140, 334, 152, 350, 182, 384, 202, 424, 232], [440, 300, 130, 300]], [[96, 252, 118, 214, 140, 196, 152, 152, 176, 124, 206, 112, 232, 92, 262, 84, 288, 96, 318, 90, 346, 108, 360, 142, 392, 158, 408, 196, 444, 236], [470, 300, 60, 300]], [[56, 272, 76, 218, 98, 176, 112, 134, 142, 108, 158, 76, 190, 62, 214, 44, 246, 42, 272, 54, 306, 46, 332, 66, 346, 92, 378, 106, 396, 146, 424, 168, 434, 216, 458, 272], [420, 272, 404, 240, 372, 212, 336, 192, 300, 182, 262, 176, 218, 180, 186, 192, 152, 210, 124, 240, 106, 272]]];
function hump(/** @type {any} */ S, /** @type {number} */ k) {
  const [top, low] = HUMP[k]; if (k === 2) S.poly('K', low, null, 0);
  // one shadow cuts through all of it, hard, from the crest to the hem; only a strip under the crest has the lamp
  const night = (/** @type {number} */ x, /** @type {number} */ y) => x < 214 - (y - 60) * 0.34 + (Math.floor(y / 12) % 2 ? 4 : 0);
  quilt(S, top, low, 250, [66, 76, 82][k], [34, 38, 40][k], (x, y, d) => (night(x, y) ? (d < 16 ? 1 : 0) : d < 22 + 10 * Math.sin(x / 31) ? 3 : d < 70 ? 2 : 1)); S.chunk(2); crest(S, top, [226, 216, 206][k], [334, 344, 328][k]);
  // the fold that hangs slack between the two places where something pushes
  const f = [[290, 148, 296, 190, 288, 230], [290, 98, 302, 150, 296, 214], [274, 56, 290, 104, 284, 150, 270, 174]][k]; S.lock('n', f, 3, 9, null, 1).lock('b', f.map((v, i) => (i % 2 ? v : v + 6)), 2, 4, null, 1);
  if (k === 2) { const hem = low.slice(2, -2); S.lock('a', hem, 6, 6).lock('m', hem.map((v, i) => (i % 2 ? v + 4 : v)), 2, 2).chunk(2); grip(S, [[146, 214, 11, -4], [158, 206, 15, -2], [170, 200, 16, 0], [183, 193, 12, 1], [326, 190, 10, -1], [339, 194, 15, 1], [353, 202, 13, 3]]); }
}
/** What stands at the edge of the picture before anything happens: indoors the frame of a door, its edge worn; outdoors a trunk, ragged, with a knot and cuts in its bark. Its tones are the darkest but one: it is a thing, not a hole */
function postAt(/** @type {any} */ S, /** @type {number} */ x, /** @type {number} */ w, /** @type {boolean} */ bark) {
  if (bark) { S.from(11).poly('A', [x + 6, 0, x + 2, 40, x + 10, 84, x + 4, 120, x + 8, 160, x - 2, 214, x - 14, 270, 480, 270, 480, 0], null, 4, 12).poly('K', [x + 24, 0, x + 20, 90, x + 28, 170, x + 22, 270, 480, 270, 480, 0], null, 3, 12); S.poly('K', [x + 10, 40, x + 20, 34, x + 24, 46, x + 18, 58, x + 10, 54], null, 1).box('B', x + 12, 36, 6, 2); for (const [a, b, l] of [[8, 6, 24], [14, 74, 30], [6, 132, 20], [16, 168, 40], [4, 226, 26]]) S.lock('K', [x + a, b, x + a + 2, b + l * 0.5, x + a - 1, b + l], 2, 4, null, 1); for (const [y, n] of [[14, 20], [66, 12], [140, 16], [196, 22]]) S.lock('B', [x + 5, y, x + 4, y + n], 2, 2, null, 1); return; }
  S.box('A', x, 0, w, 270).box('K', x + 6, 0, 4, 270).box('K', x + 18, 0, w - 18, 270); for (const [y, n] of [[0, 34], [46, 16], [74, 18], [150, 12], [176, 30], [228, 18]]) S.box('B', x, y, 2, n); S.box('K', x, 64, 4, 4).box('K', x, 204, 4, 6).box('A', x + 18, 196, 10, 2);
}
/** Who the post is. Never more than 45 dots of him in the picture: k 0 an ear stands out of its edge · 1 the edge of a cheek, and hair that hangs in strands · 2 one eye, half of it cut off by the edge of the picture */
function poster(/** @type {any} */ S, /** @type {number} */ k) {
  // (two tones over what a light from behind would leave of him: in a dark corridor nobody saw him)
  const up = (/** @type {string} */ c) => (/[1-4]/.test(c) ? String(Math.min(5, Number(c) + 2)) : c), x = [444, 438, 434][k]; S.from(7);
  if (k) {
    // hair from above, in front of the ear and behind it, its ends in steps; then a cheek that goes back into the dark under the jaw
    S.poly(up('3'), [x + 8, 92, x + 46, 84, x + 46, 176, x + 36, 180, x + 22, 170, x + 12, 152, x + 8, 128], null, 1.6, 8); S.poly(up('2'), [x + 26, 84, x + 46, 84, x + 46, 134, x + 36, 128, x + 28, 114], null, 1, 8).poly(up('1'), [x + 20, 140, x + 34, 148, x + 46, 146, x + 46, 176, x + 36, 180, x + 24, 170], null, 1.6, 8);
    // the edge of the cheek and of the jaw against the light: four pieces, no line
    for (const [a, b, c, d] of [[8, 124, 6, 12], [10, 140, 4, 8], [14, 152, 6, 6], [22, 164, 6, 4]]) S.box(up('4'), x + a, b, c, d); for (const [a, b, c, d] of [[14, 122, 4, 16], [14, 138, 6, 12], [26, 128, 8, 4]]) S.box(up('3'), x + a, b, c, d);
    for (const [a, l, w] of [[2, 96, 7], [12, 58, 8], [21, 70, 7], [32, 54, 10], [42, 56, 8]]) S.lock('K', [x + a + 6, 40, x + a + 1, 40 + l * 0.5, x + a - 2, 40 + l], w, 3, null, 1.6); S.poly('K', [x + 10, 46, x + 20, 36, 480, 30, 480, 66, x + 12, 70, x + 6, 60], null, 1.6, 8); S.lock('A', [x + 10, 50, x + 6, 78, x + 3, 120], 4, 2, null, 1).lock('A', [x + 20, 44, x + 17, 92], 3, 2, null, 1).lock('B', [x + 8, 58, x + 5, 76], 2, 2, null, 0);
    S.poly('K', [x + 24, 178, 480, 168, 480, 270, x + 2, 270, x + 6, 234, x + 18, 208], null, 1.6, 8).lock('A', [x + 20, 206, x + 8, 232, x + 4, 268], 3, 3, null, 1.6);
  }
  // the ear: what one sees first
  const e = x - (k ? 2 : 4); S.poly(up('2'), [e + 10, 98, e + 2, 94, e - 4, 98, e - 6, 110, e - 3, 122, e + 3, 131, e + 9, 130], null, 0.6).poly(up('4'), [e + 1, 95, e - 4, 99, e - 6, 110, e - 4, 119, e - 1, 119, e - 2, 110, e + 1, 101, e + 6, 99], null, 0.4).poly('0', [e + 4, 104, e + 10, 102, e + 10, 120, e + 4, 116], null, 0);
  S.chunk(2); if (k > 1) S.box('0', 462, 102, 18, 12).box('K', 462, 98, 18, 4).stamp(466, 104, '..5566KKKK6655/5566KKKKKK6655/5566W6KKKK6655/..5566KKKK55../....44444444..');
}

/** An eye no larger than 10 x 5: the white of it in the shade of its lid, the iris in the corner. d: where it looks, 1 right */
const eyeAt = (/** @type {any} */ S, /** @type {number} */ x, /** @type {number} */ y, d = 1, lit = true) => S.stamp(x, y, lit ? '..34443../.4566KK4./4566KK564/.455KK44./...444...' : '..11111../.11.KK11./11..KK211/...111....', d < 0);
/** One eye behind glass, far too large for it, and the skin round it: q the places where there is glass, cx cy its middle, u half its width, n: the side of the nose, lx: where it looks. Nowhere is the whole of it to be seen */
function paneEye(/** @type {any} */ S, /** @type {number[][]} */ Q, /** @type {number} */ cx, /** @type {number} */ cy, /** @type {number} */ u, /** @type {number} */ n, /** @type {boolean} */ open, /** @type {number} */ lx) {
  const P = (/** @type {number[]} */ ...a) => a.map((v, i) => (i & 1 ? cy + v * u : cx + v * u * n)), px = u > 34 ? 2 : 1;
  for (const [x0, y0, x1, y1] of Q) S.box('2', x0, y0, x1 - x0, y1 - y0);
  cut(S, '1', P(-3, -4, 3, -4, 3, -0.6, 0.7, -0.84, -0.3, -0.76, -1.6, -0.3, -3, 0.1), '2', 1.2); cut(S, '0', P(-3, -4, 3, -4, 3, -1.3, 0.4, -1.3, -3, -0.9), '12', 1.4); cut(S, '3', P(-3, 1.3, -0.5, 1.1, 0.5, 0.96, 3, 0.8, 3, 4, -3, 4), '2', 1.2);
  cut(S, '1', P(1.12, 0.22, 0.8, -0.5, 0.1, -0.7, -0.6, -0.58, -1.12, 0.02, -0.7, 0.54, 0, 0.7, 0.7, 0.56), '23', 1);
  if (!open) { cut(S, '2', P(0.98, 0.16, 0.66, -0.34, 0.1, -0.5, -0.5, -0.4, -0.96, 0.04, -0.4, 0.34, 0.2, 0.4, 0.7, 0.3), '1', 0.8); S.stroke('K', P(0.96, 0.2).concat(2 * px, P(0.5, 0.4), 3 * px, P(-0.1, 0.44), 3 * px, P(-0.6, 0.3), 3 * px, P(-0.98, 0.04), 2 * px)); return; }
  const ix = cx + lx * u * 0.24, iy = cy + u * 0.08, R = u * 0.46;
  S.poly('4', P(0.98, 0.2, 0.66, -0.24, 0.1, -0.42, -0.5, -0.34, -0.96, 0.06, -0.5, 0.42, 0.1, 0.54, 0.66, 0.42), null, 0.6).poly('3', P(-0.96, 0.06, -0.5, -0.34, 0.1, -0.42, 0.66, -0.24, 0.98, 0.2, 0.5, 0.1, 0, 0.02, -0.5, 0.08), '4', 0.6);
  for (const [c, r] of /** @type {[string, number][]} */ ([['K', R], ['2', R * 0.86], ['1', R * 0.7], ['K', R * 0.46]])) for (let y = -Math.ceil(r); y <= r; y++) { const e = Math.sqrt(Math.max(0, r * r + 1 - y * y)); S.box(c, ix - e, iy + y, e * 2, 1, '23410K'); }
  // the lid lies heavy on it, and heavier at the outer end: a third of the iris is under it. The lower lid has no dark line
  S.poly('1', P(1.06, 0.2, 0.74, -0.46, 0.1, -0.64, -0.6, -0.52, -1.06, 0.04, -0.56, -0.16, 0.1, -0.2, 0.66, -0.06), null, 0.6).stroke('K', P(1.02, 0.24).concat(2 * px, P(0.64, -0.08), 2 * px, P(0.1, -0.2), 3 * px, P(-0.5, -0.17), 4 * px, P(-1, 0.08), 3 + 3 * px)).stroke('0', P(0.7, -0.52).concat(px, P(0, -0.7), 2 * px, P(-0.7, -0.5), px)).stroke('4', P(0.5, 0.5).concat(px, P(0, 0.6), px, P(-0.5, 0.46), px));
  S.box('5', ix - R * 0.42, iy + R * 0.16, 2, 2);
}
/** a leg that passes for a trunk; the lantern stands between the two, the night outside */
function leg(/** @type {any} */ S, /** @type {number} */ side, /** @type {number[]} */ p, /** @type {number} */ n, /** @type {boolean} */ toes) {
  const [x, y] = p.slice(-3); S.from(n).limb(['C', 'K', 'g', 'h', 'i', 'j'], p, { light: [-side, 0.15], at: [-0.84, -0.4, 0.08, 0.5, 0.82], wob: 0.12, every: 11, edge: 2.2 });
  for (const [dx, dy, r] of toes ? [[-21, 8, 5], [-8, 12, 5.4], [6, 13, 5.4], [19, 9, 5]] : [[-24, 5, 3], [-10, 9, 4], [9, 9, 4], [23, 5, 3]]) S.limb(['K', 'g', 'h', 'i'], [x + dx * 0.25, y - 6, 7, x + dx * 0.7, y + dy * 0.6, toes ? 5.4 : 4.6, x + dx, y + dy, r * 0.7], { light: [-side, -0.3], at: [-0.1, 0.35, 0.74] });
  for (let i = 0; i < 9; i++) { const u = ((i * 0.37 + n * 0.13) % 1) * 0.86 + 0.06, k = Math.min(p.length / 3 - 2, Math.floor(u * (p.length / 3 - 1))), f = u * (p.length / 3 - 1) - k, q = (/** @type {number} */ j) => p[k * 3 + j] + (p[k * 3 + 3 + j] - p[k * 3 + j]) * f, bx = q(0) - side * q(2) * (0.1 + 0.5 * ((i * 0.61) % 1)); S.stroke('K', [bx, q(1), 2, bx + ((i % 3) - 1), q(1) + 7 + (i % 4) * 4, 2], 'ghij'); }
}
const STRAIGHT = [[196, -6, 15, 194, 60, 15, 197, 120, 14.5, 192, 176, 15, 190, 228, 17], [328, -6, 12, 331, 64, 12, 326, 126, 11.5, 332, 180, 12, 334, 222, 14]];
/** (the near leg with its knee high and outward; the other one thinner, its knee lower and bent to the wrong side) */
const BENT = [[[206, -6, 20, 184, 46, 19, 166, 90, 20, 168, 104, 19, 180, 160, 14, 190, 228, 15], [318, -6, 15, 326, 54, 14, 316, 110, 15, 319, 124, 14, 334, 172, 11, 334, 222, 12]], [[214, -6, 23, 176, 40, 20, 146, 84, 21, 149, 100, 20, 172, 164, 14, 198, 238, 15], [310, -6, 18, 324, 50, 15, 302, 108, 16, 307, 124, 15, 334, 174, 11, 336, 222, 12]]];
const PLAIN = [[58, -6, 9, 60, 110, 9, 55, 206, 11], [446, -6, 11, 443, 100, 11, 447, 208, 13]];
const knee = (/** @type {any} */ S, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ d) => S.poly('i', [x - d * 2, y - 12, x - d * 12, y - 8, x - d * 16, y + 4, x - d * 9, y + 12, x - d * 2, y + 6], 'ghj', 0.8, 4).poly('j', [x - d * 8, y - 6, x - d * 14, y + 2, x - d * 9, y + 8], 'i', 0.6, 4).stroke('K', [x + d * 2, y - 13, 2, x - d * 4, y + 1, 2, x, y + 14, 2]);
/** hair that hangs, its strands unequal: from x0 to x1, from y0 down to about y1 */
const strands = (/** @type {any} */ S, /** @type {string} */ c, /** @type {number} */ x, /** @type {number} */ y0, /** @type {number[][]} */ L, sway = 0) => { for (const [dx, l, w] of L) S.lock(c, [x + dx * 0.9, y0, x + dx, y0 + l * 0.4, x + dx + sway * 0.5, y0 + l * 0.75, x + dx * 0.96 + sway, y0 + l], w, 2, null, 0.8); return S; };
/** where it hangs, px from the left edge of the picture: away from who it comes for. (episode.js asks it for the nearest lamp) @param {number} s @param {number} w @param {number} [whoX] */
export const hairAt = (s, w, whoX) => { const u = whoX === undefined ? 0.66 : 0.5 + 0.5 * Math.min(0.5, Math.abs(whoX - w / 2) / w); return Math.round(w * (s > 0 ? u : 1 - u)); };
/** the same pen, k times as large about the corner of the sheet @param {any} S @param {number} k @returns {any} */
function larger(S, k) { const Q = /** @type {any} */ ({ from: (/** @type {number} */ n) => (S.from(n), Q), lock: (/** @type {any} */ c, /** @type {number[]} */ p, /** @type {number} */ a, /** @type {number} */ b, /** @type {any} */ o, w = 0) => (S.lock(c, p.map((v) => v * k), a * k, b * k, o, w), Q), poly: (/** @type {any} */ c, /** @type {number[]} */ p, /** @type {any} */ o, w = 0, /** @type {any} */ e) => (S.poly(c, p.map((v) => v * k), o, w, e), Q) }); return Q; }
/** Somebody who hangs head down out of the upper edge: hair from a crown below, and over it, cut off by the picture, a forehead and one eye. The light comes from the right. dy: how far up it still is */
function hanging(/** @type {any} */ S0, /** @type {number} */ x0, /** @type {number} */ dy0, /** @type {number} */ sway, /** @type {boolean} */ eye) {
  // (drawn at the size of a head of 60 dots and set down 1.3 times as large; the longest hair still ends over the floor)
  const M = 1.3, x = x0 / M, dy = dy0 / M, S = larger(S0, M); S.from(9); const P = (/** @type {number[]} */ ...a) => a.map((v, i) => (i & 1 ? v + dy : x + v));
  // the hair in six clumps that all lean one way and end thin; between them one sees the room
  const clump = (/** @type {string} */ k, /** @type {number[][]} */ L) => { for (const [a, l, w, e] of L) S.lock(k, [x + a * 0.8, 52 + dy, x + a, 60 + l * 0.4 + dy, x + a + sway * 0.6, 60 + l * 0.75 + dy, x + a + sway, 60 + l + dy], w, e, null, 1.6); };
  clump('K', [[-32, 48, 14, 2], [-20, 82, 15, 3], [-5, 66, 17, 2], [10, 95, 16, 3], [23, 60, 14, 2], [33, 38, 10, 2]]);
  cut(S, 'K', P(-30, -20, 30, -20, 37, 8, 37, 40, 30, 58, 14, 68, -12, 68, -30, 58, -37, 38, -36, 8));
  // half a face the wrong way up, in one piece as far as the lamp comes: the picture cuts it at the nose, its forehead is lowest and ends in hair. Its other half is black
  cut(S, '3', P(2, -20, 27, -20, 32, 2, 33, 24, 30, 42, 22, 52, 8, 50, -2, 44, -4, 26, 0, 6), null, 1); cut(S, '4', P(22, -20, 27, -20, 32, 2, 33, 24, 30, 42, 24, 48, 20, 36, 25, 24, 20, 20, 25, 4), null, 1); cut(S, '2', P(2, -20, 8, -20, 8, 0, 4, 8, 6, 26, 2, 46, -2, 44, -4, 26, 0, 6), null, 1);
  S.poly('0', P(4, 6, 12, 1, 24, 3, 28, 10, 26, 18, 10, 20, 4, 16), null, 1).poly('1', P(2, 17, 12, 20, 28, 15, 29, 20, 14, 25, 3, 22), null, 0.6).poly('2', P(4, 28, 14, 30, 26, 26, 20, 32, 8, 33), null, 0.6);
  // hair over it, and the lamp on its side
  clump('K', [[-10, 34, 9, 2], [4, 18, 7, 2], [27, 30, 7, 2]]); for (const [a, b, c2, d, w] of [[-4, 60, 0, 10, 9], [6, 60, 8, 32, 7], [16, 62, 15, 38, 6], [25, 60, 24, 34, 7], [33, 60, 30, 14, 5]]) S.lock('K', P(a, b, (a + c2) / 2 + 1, (b + d) / 2, c2, d), w, 1, null, 1);
  S.lock('B', [x + 35, 20 + dy, x + 36, 48 + dy, x + 33 + sway * 0.4, 84 + dy], 3, 2, null, 1).lock('C', [x + 24, 66 + dy, x + 24 + sway * 0.5, 104 + dy], 3, 2, null, 1).lock('C', [x + 12, 70 + dy, x + 12 + sway * 0.5, 122 + dy], 3, 2, null, 1).lock('A', [x - 18, 62 + dy, x - 19 + sway * 0.6, 116 + dy], 4, 2, null, 1).lock('A', [x - 4, 66 + dy, x - 4 + sway * 0.5, 104 + dy], 3, 2, null, 1);
  S0.chunk(2); if (eye) { const X = Math.round((x0 + 11) / 2) * 2, Y = Math.round((dy0 + 10) / 2) * 2; S0.stamp(X, Y, '..5566KKKK6655../556666KKKK666655/..5566KKWK6655../....44444444....'); }
}
/** colour c, k times as bright */
const dull = (/** @type {number} */ c, /** @type {number} */ k) => (Math.round((c >> 16) * k) << 16) | (Math.round(((c >> 8) & 255) * k) << 8) | Math.round((c & 255) * k);
/** three tones of what somebody wears between two heights, dark to light @param {any} B his dots @param {number} a @param {number} b shares of his height */
const clothOf = (B, a, b) => { const L = [...B.C.subarray(Math.round(B.h * a) * B.w, Math.round(B.h * b) * B.w)].filter((c) => c >= 0).sort((p, q) => lum(p) - lum(q)), q = (/** @type {number} */ u) => L[Math.min(L.length - 1, Math.floor(L.length * u))] ?? 0x303640; return [q(0.12), q(0.5), q(0.86)]; };
/** his own figure from behind; over: without its head, which hangs down his back @param {any} S @param {any} B */
function backward(S, B, /** @type {number} */ x, /** @type {number} */ y, /** @type {boolean} */ over) { const neck = B.head[1] + B.head[2] * 1.15; S.lay(B, x, y, (_u, v, c) => (over && B.y + v < neck ? -1 : c)); return y + neck; }
/** a head upside down, 12 x 14 at a man of 62: chin on top, the mouth under it, two eyes below the mouth, and hair that hangs free. k: size */
function inverted(/** @type {any} */ S, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ k, /** @type {number} */ lit, hair = 'K') {
  const P = (/** @type {number[]} */ ...p) => p.map((v, i) => (i & 1 ? y + v * k : x + v * k)); S.poly('4', P(-3, 0, 3, 0, 5, 3, 6, 8, 5, 12, -5, 12, -6, 8, -5, 3), null, 0).poly(lit > 0 ? '2' : '5', P(-3, 0, -1, 0, -2, 6, -1, 12, -5, 12, -6, 8, -5, 3), null, 0).poly(lit > 0 ? '5' : '2', P(3, 0, 5, 3, 6, 8, 5, 12, 2, 12, 3, 6), null, 0);
  S.poly(hair, P(-6, 10, -3, 11, 3, 11, 6, 9, 6, 13, 5, 18, 4, 14, 2, 20, 1, 14, -1, 19, -3, 14, -4, 17, -6, 13), null, 0).box('K', x - 2 * k, y + 3 * k, 4 * k, 1); const e = Math.max(2, Math.round(2 * k)); for (const d of [-1, 1]) S.box('K', x + d * 3 * k - e / 2 - (d > 0 ? 0 : 0), y + 7 * k, e, e).box('5', x + d * 3 * k - e / 2 + (d > 0 ? e - 1 : 0), y + 7 * k, 1, 1);
}
/** Over backwards, on hands and feet, seen from the side: his belly is the highest of him, elbows and knees are corners, his head hangs between his arms the wrong way up. x, y: the floor under the middle; k: size; s: the side his head is on */
function bridge(/** @type {any} */ S, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ k, /** @type {number} */ s, /** @type {number[]} */ top, /** @type {number[]} */ leg, /** @type {number} */ lit) {
  const P = (/** @type {number[]} */ ...p) => p.map((v, i) => (i & 1 ? y + v * k : x + s * v * k)), bar = (/** @type {any} */ a, /** @type {any} */ b, /** @type {number[]} */ p, /** @type {number} */ w0, /** @type {number} */ w1) => { S.lock(a, P(...p), w0 * k, w1 * k, null, 0); S.lock(b, P(...p.map((v, i) => (i & 1 ? v - 0.8 : v + (lit * s > 0 ? 0.9 : -0.9)))), w0 * k * 0.42, w1 * k * 0.42, null, 0); };
  // what is farther from us, one tone down
  bar(leg[0], leg[0], [-16, -38, -32, -36], 7, 6); bar(leg[0], leg[0], [-32, -37, -30, -2], 5.5, 4); bar(top[0], top[0], [24, -38, 38, -24], 6, 5); bar('1', '1', [38, -25, 33, -3], 3.6, 3); S.box('1', x + s * 33 * k - 3, y - 2, 7, 2).box('0', x - s * 32 * k - 4, y - 2, 9, 2);
  // hips, belly, chest: an arch that is too high; the shirt has slid and leaves a strip of skin
  S.poly(leg[1], P(-22, -36, -18, -45, -8, -52, -2, -53, -2, -40, -12, -33), null, 0.5).poly(leg[2], P(-18, -45, -8, -52, -2, -53, -2, -50, -9, -48), null, 0).poly('3', P(-3, -53, 4, -55, 5, -42, -3, -41), null, 0).poly('4', P(-3, -53, 4, -55, 4, -52, -3, -50), null, 0);
  S.poly(top[1], P(4, -55, 14, -53, 24, -46, 30, -38, 27, -31, 20, -32, 12, -38, 4, -42), null, 0.5).poly(top[2], P(4, -55, 14, -53, 24, -46, 30, -38, 26, -40, 16, -48, 4, -51), null, 0).poly(top[0], P(4, -42, 12, -38, 20, -32, 27, -31, 26, -34, 16, -41, 4, -46), null, 0);
  // the near leg: a knee that is higher than his hip; the near arm: an elbow that points away from his head
  bar(leg[1], leg[2], [-16, -40, -34, -44], 8, 6.5); bar(leg[1], leg[2], [-33, -45, -39, -4], 6.5, 4.5); S.poly('2', P(-43, -3, -35, -4, -32, 0, -44, 0), null, 0).box('3', x - s * 40 * k - 2, y - 3 * k, 5, 1);
  bar(top[1], top[2], [26, -36, 18, -20], 6.5, 5.5); bar('2', '4', [18, -21, 25, -3], 4, 3.2); S.poly('3', P(22, -3, 28, -3, 31, 0, 21, 0), null, 0);
}
/** One that hunts (dog, wolf, bear, cat), from the right, the light on it from the left and from above. Nothing of its body but what the neck needs */
function hunter(/** @type {any} */ S, /** @type {string} */ kind) {
  const cat = kind === 'cat', bear = kind === 'bear';
  cut(S, 'q', [480, 92, 456, 84, 438, 92, 420, 84, 402, 96, 384, 118, 362, 132, 344, 138, 330, 138, 312, 142, 296, 148, 280, 164, 256, 174, 234, 180, 222, 186, 218, 196, 224, 206, 246, 212, 268, 220, 292, 224, 312, 222, 334, 234, 350, 252, 356, 274, 480, 274]);
  for (const [x, y] of [[340, 142], [316, 146]]) S.poly('q', bear ? [x - 10, y, x - 12, y - 12, x - 4, y - 18, x + 8, y - 12, x + 10, y] : cat ? [x - 10, y, x - 8, y - 24, x + 10, y] : [x - 9, y + 2, x - 2, y - 28, x + 10, y - 14, x + 14, y], null, 1).poly('p', [x - 2, y, x, y - 14, x + 8, y - 8, x + 9, y], null, 0.8);
  // the night side: under the jaw, behind the cheek, and the whole of its chest, with one hard edge
  cut(S, 'p', [480, 126, 448, 138, 424, 162, 396, 168, 372, 186, 352, 184, 338, 200, 318, 204, 300, 212, 268, 212, 246, 208, 268, 222, 292, 226, 312, 224, 334, 236, 350, 254, 356, 274, 480, 274]);
  // what the lamp lies on: the shoulder, the neck, the brow, the bridge of the nose
  cut(S, 'r', [456, 84, 438, 92, 420, 84, 402, 96, 384, 118, 362, 132, 346, 138, 352, 150, 374, 146, 398, 128, 420, 118, 446, 108, 480, 108, 480, 92]); cut(S, 'r', [312, 142, 296, 148, 280, 164, 256, 174, 234, 180, 236, 188, 262, 184, 286, 178, 306, 166, 324, 152]); S.lock('s', [416, 86, 402, 98, 386, 118], 3, 3, null, 1).lock('s', [296, 149, 281, 164, 262, 173], 3, 3, null, 1).lock('s', [442, 91, 456, 85], 3, 3, null, 1);
  // fur that stands along its back, a nose, a shut mouth, two teeth
  for (const [x, y] of [[394, 104], [412, 90], [430, 88], [448, 88], [464, 88], [372, 126]]) S.poly('q', [x, y + 6, x - 2, y - 8, x + 10, y + 4], null, 0); S.poly('p', [218, 186, 230, 182, 236, 188, 230, 196, 218, 196], null, 0.6).stroke('p', [226, 202, 2, 250, 204, 3, 280, 204, 3, 302, 196, 2]).box('s', 242, 206, 2, 6).box('s', 256, 206, 2, 4);
}
/** One that grazes (goat, sheep, cow, horse, deer): a long head hung level in front of the chest, the eye at its side */
function grazer(/** @type {any} */ S, /** @type {string} */ kind) {
  const horn = HORNS.test(kind);
  if (horn) for (const [x, k] of [[336, 1], [322, 0.86]]) S.lock(k < 1 ? 'q' : 'r', [x, 112, x + 8 * k, 84, x + 26 * k, 62, x + 54 * k, 52, x + 76 * k, 60], 10, 3, null, 1).lock('p', [x + 6, 112, x + 14 * k, 86, x + 30 * k, 68, x + 52 * k, 58], 4, 2, null, 1);
  cut(S, 'q', [480, 96, 462, 90, 446, 98, 428, 92, 410, 100, 392, 116, 372, 122, 354, 118, 340, 106, 322, 106, 308, 116, 294, 136, 276, 162, 258, 184, 244, 196, 240, 208, 246, 218, 262, 222, 280, 214, 302, 200, 326, 186, 344, 184, 356, 200, 362, 232, 358, 274, 480, 274]);
  S.poly('q', [342, 116, 362, 112, 382, 120, 392, 132, 372, 134, 350, 130], null, 1).poly('p', [352, 120, 372, 122, 384, 130, 366, 130], null, 0.8);
  cut(S, 'p', [480, 132, 444, 146, 424, 138, 404, 156, 382, 150, 362, 162, 346, 158, 330, 172, 306, 182, 284, 200, 262, 208, 248, 214, 262, 224, 280, 216, 302, 202, 326, 188, 344, 186, 356, 202, 362, 232, 358, 274, 480, 274]);
  cut(S, 'r', [480, 96, 462, 90, 446, 98, 428, 92, 410, 100, 392, 116, 376, 122, 388, 132, 408, 122, 432, 112, 456, 110, 480, 114]); cut(S, 'r', [322, 106, 308, 116, 294, 136, 276, 162, 258, 184, 250, 192, 262, 194, 282, 176, 300, 152, 316, 132, 330, 116]); S.lock('s', [309, 117, 295, 137, 278, 162], 3, 3, null, 1).lock('s', [426, 94, 411, 101, 397, 113], 3, 3, null, 1);
  // nostril, the line of the mouth; a beard, or wool
  S.poly('p', [248, 200, 256, 198, 256, 206, 250, 206], null, 0).stroke('p', [244, 214, 2, 262, 212, 3, 278, 202, 2]); if (kind === 'goat') S.poly('q', [272, 214, 290, 206, 296, 220, 288, 248, 282, 232, 276, 244, 272, 228], null, 1.6, 6).poly('p', [284, 212, 294, 210, 295, 222, 288, 246, 286, 228], null, 1); else if (kind === 'sheep') for (let i = 0; i < 9; i++) S.poly(i % 3 ? 'r' : 's', [392 + i * 10, 104 + (i % 3) * 8, 400 + i * 10, 98 + (i % 3) * 8, 406 + i * 10, 106 + (i % 3) * 8, 398 + i * 10, 112 + (i % 3) * 8], null, 1);
}
const FUR = /** @type {Record<string, number>} */ ({ dog: 0x9a7a58, hound: 0x8a6a4c, wolf: 0x8a8a92, goat: 0xd0c4b0, sheep: 0xe0d8c4, cow: 0xb08a68, bull: 0x7c5a44, horse: 0x8c6444, deer: 0xb08458, doe: 0xb08458, bear: 0x745440, cat: 0x8a8078, fox: 0xc07a44 });
const HORNS = /^(goat|bull|cow|deer)$/;
/** the tones of a coat, dark to light, from its own dots */
const coatOf = (/** @type {any} */ B) => { const L = [...B.C].filter((c) => c >= 0).sort((a, b) => lum(a) - lum(b)), q = (/** @type {number} */ u) => L[Math.min(L.length - 1, Math.floor(L.length * u))] ?? 0x202020; return [q(0.04), q(0.25), q(0.55), q(0.9)]; };
const lum = (/** @type {number} */ c) => 0.3 * (c >> 16) + 0.59 * ((c >> 8) & 255) + 0.11 * (c & 255);
/** the head of an animal from the front, r dots from ear to ear halved: wider at the brow, narrow at the nose @param {any} S @param {any[]} T its tones @returns {number[][]} its eyes */
function facing(S, /** @type {any[]} */ T, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ r, /** @type {number} */ lit, /** @type {string} */ kind) {
  const P = (/** @type {number[]} */ ...p) => p.map((v, i) => (i & 1 ? y + v * r : x + v * r)), ear = /^(goat|sheep|cow|bull|deer|doe)$/.test(kind);
  for (const d of [-1, 1]) { S.poly(d === lit ? T[2] : T[1], ear ? P(d * 0.5, -0.5, d * 1.5, -0.5, d * 1.6, -0.15, d * 0.6, 0.05) : P(d * 0.2, -0.7, d * 0.75, -1.5, d * 0.9, -0.4), null, 0); if (HORNS.test(kind)) S.lock(T[3], P(d * 0.35, -0.8, d * 0.5, -1.6, d * (kind === 'goat' ? 0.9 : 1.1), kind === 'goat' ? -2.1 : -1.9), Math.max(1.5, r * 0.3), 1, null, 0); }
  S.poly(T[2], P(-0.7, -0.85, 0.7, -0.85, 0.75, -0.1, 0.42, 1.25, -0.42, 1.25, -0.75, -0.1), null, 0).poly(T[1], lit > 0 ? P(-0.7, -0.85, -0.1, -0.85, -0.15, 1.25, -0.42, 1.25, -0.75, -0.1) : P(0.7, -0.85, 0.1, -0.85, 0.15, 1.25, 0.42, 1.25, 0.75, -0.1), null, 0).poly(T[3], lit > 0 ? P(0.4, -0.8, 0.75, -0.6, 0.72, 0, 0.45, 0.2) : P(-0.4, -0.8, -0.75, -0.6, -0.72, 0, -0.45, 0.2), null, 0).box(T[0], x - r * 0.3, y + r * 0.9, Math.max(2, r * 0.6), Math.max(1, r * 0.3));
  return [-1, 1].map((d) => [Math.round(x + d * r * 0.45 - (d < 0 ? 1 : 0)), Math.round(y - r * 0.15)]);
}
/** an animal on its hind legs, as tall as h. up: 0.5 half raised, 1 like a man. The forelegs hang */
function upright(/** @type {any} */ S, /** @type {any[]} */ T, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ h, /** @type {number} */ up, /** @type {number} */ s, /** @type {number} */ lit, /** @type {string} */ kind) {
  const R = (/** @type {number[]} */ ...p) => p.map((v, i) => (i % 3 === 0 ? x + s * v * h : i % 3 === 1 ? y - v * h : Math.max(1.2, v * h))), lamp = { light: [lit, -0.35], at: [-0.35, 0.3, 0.78], wob: 0.16, every: 5, edge: 0.7 }, l = (1 - up) * 0.62, sh = 0.79 - (1 - up) * 0.36;
  S.limb(T, R(-0.05, 0.36, 0.06, -0.12, 0.14, 0.03, -0.09, 0.02, 0.022), lamp);                                  // (the far hind leg, the tail, the near leg with its hock behind)
  if (up < 1) S.limb([T[0], T[1]], R(l * 0.5, sh - 0.02, 0.034, l + 0.1, sh - 0.2, 0.024, l + 0.085, sh - 0.35, 0.018), { ...lamp, at: [0.1] });
  S.limb(T, R(0, 0.36, 0.1, l * 0.45 - 0.01, (0.36 + sh) / 2, 0.125, l, sh, 0.085), lamp); S.limb(T, R(0.01, 0.35, 0.085, 0.08, 0.24, 0.05, -0.03, 0.12, 0.028, 0, 0.03, 0.022, 0.05, 0.012, 0.018), lamp);
  S.limb(T, R(l, sh, 0.07, l + 0.01, sh + 0.09, 0.055), lamp); if (up < 1) S.limb(T, R(l + 0.02, sh - 0.02, 0.042, l + 0.12, sh - 0.17, 0.026, l + 0.1, sh - 0.33, 0.02, l + 0.115, sh - 0.36, 0.022), lamp); else { const P = (/** @type {number[]} */ ...p) => p.map((v, i) => (i & 1 ? y - v * h : x + s * v * h)); S.poly(T[3], P(0.06, 0.7, 0.1, 0.56, 0.1, 0.42, 0.05, 0.36, 0.02, 0.5), null, 0.4); for (const [u, q] of [[0.17, T[1]], [0.215, T[2]]]) { S.lock(q, P(0.05, sh - 0.01, u, sh - 0.06, u + 0.01, sh - 0.26, u, sh - 0.44), 3.4, 2.4, null, 0); S.box(T[0], x + s * u * h - 1.5, y - (sh - 0.43) * h, 3, 3); } }
  return facing(S, T, x + s * (l + 0.015) * h, y - (sh + 0.13) * h, h * 0.075, lit, kind);
}
/** who belongs to a place, and is seen once too often there */
const STAFF = /** @type {Record<string, string>} */ ({ ward: 'nurse', morgue: 'nurse', operating_room: 'nurse', corridor: 'nurse', church_convent: 'nun', inn: 'oldWoman', bedroom: 'oldMan', living_room: 'oldWoman', home_kitchen: 'oldMan', school_classroom: 'oldWoman', office: 'businessman', archive: 'archivist', lab: 'researcher', control_room: 'operator', cafeteria: 'baker', bar_diner: 'woman', department_store: 'woman', interview_room: 'policeman' });
const DUST = (/** @type {number} */ i, /** @type {number} */ k) => hand(i, k, 77);
/** dust out of one place of the ceiling, n frames after the step: it falls in crumbs of 1 and 2 dots and thins out. @returns {number[][]} */
function dust(/** @type {number} */ x, /** @type {number} */ top, /** @type {number} */ floor, /** @type {number} */ n, /** @type {number} */ seed, /** @type {number[]} */ tones, many = 16) {
  const out = []; for (let i = 0; i < many; i++) { const t = n - DUST(i, seed) * 9, v = 2.4 + DUST(i, seed + 1) * 2.2; if (t < 0) continue; const y = top + v * t + 0.16 * t * t; if (y > floor || t > 30) continue; const q = DUST(i, seed + 2) > 0.6 ? 2 : 1; out.push([Math.round(x + (DUST(i, seed + 3) - 0.5) * (10 + t * 0.5)), Math.round(y), q, q + (t > 6 ? 1 : 0), tones[i % 3 ? 0 : 1]]); } return out;
}
/** a crow in flight, about 46 dots wide: body, tail and beak, both wings in one of five places. d: the way it flies @param {any} S */
function bird(S, /** @type {number} */ x, /** @type {number} */ y, /** @type {number} */ d, /** @type {number} */ k) {
  const P = (/** @type {number[]} */ ...p) => p.map((v, i) => (i & 1 ? y + v : x + d * v)), wing = [[-9, -23, -19, -20, -13, -6], [-19, -13, -25, -6, -14, -1], [-17, 7, -11, 15, -5, 8], [-4, 17, 3, 19, 3, 8], [-15, -19, -23, -14, -14, -4]][k], [a, b, e, f, g, h] = wing;
  S.poly('K', P(5, -2, a + 13, b + 3, e + 13, f + 4, g + 12, h + 1, -2, 1), null, 0);                                     // (the far wing)
  S.poly('A', P(-13, -1, -6, -4, 5, -4, 11, -6, 16, -4, 17, -2, 22, -1, 16, 0, 10, 3, 1, 5, -8, 3, -22, 5, -24, 1), null, 0).poly('C', P(-6, -4, 5, -4, 11, -6, 15, -4, 10, -3, -4, -2), null, 0);
  S.poly('A', P(6, -2, a + 3, b, a, b, e, f, g, h, -6, 2), null, 0).poly('B', P(6, -2, a + 3, b, a, b, (a + g) / 2, (b + h) / 2), null, 0).stroke('D', [...P(6, -3).concat(1), ...P((6 + a) / 2 + 2, (b - 3) / 2).concat(2), ...P(a + 1, b).concat(1)]); for (const q of [0.25, 0.5, 0.75]) S.stroke('C', [...P(a + (e - a) * q, b + (f - b) * q).concat(1), ...P(a + (e - a) * q + (3 - a) * 0.45, b + (f - b) * q + (0 - b) * 0.45).concat(1)]);
  S.box('E', x + d * 13, y - 5, 1, 1).stroke('C', [...P(17, -3).concat(1), ...P(21, -1).concat(1)]);
}

/** @typedef {{ before?: Layer[] | ((f: number) => Layer[]), steps: Layer[][], live?: (f: number) => number[][], zl?: number }} Drawing */
/** @type {Record<string, (c: Ctx) => Drawing>} the scares, as said in HITS */
const DRAW = {
  beds(c) {
    // (on the side of the picture where he is not, and where it hides fewer of the other beds)
    const right = (c.lit > 0) === (c.s > 0), off = right ? c.w - 262 : 0, near = (/** @type {number} */ k) => { const S = c.P(c.w, c.h).at(off); nearBed(S); if (k >= 0) { S.at(off - 10); sheeted(S, k); S.at(off); } (/morgue|operating/.test(c.place) ? trolley : rail)(S); S.at(); if (c.lit < 0) S.flip(); return { p: S, z: 0.06 }; };
    const beds = c.marks.filter((m, i, L) => m.w < 130 && (Math.abs(m.x - c.who.x) > 16 || m.z > 0.45) && !L.slice(0, i).some((q) => Math.abs(q.x - m.x) < 9 && Math.abs(q.z - m.z) < 0.02)), all = beds.map((m, i) => { const S = c.P(c.w, c.h); sitter(S, m.x - c.lit * 2 * m.k, (m.floor ?? m.y + 20 * m.k) - 19 * m.k, Math.max(18, 33 * m.k), c.lit, i * 5 + 1); return { p: S, z: m.z - 0.012 }; });
    return { before: [near(-1)], steps: [[...all, near(0)], [...all, near(1)], [...all, near(2)]] };
  },
  quilt(c) {
    const pic = (/** @type {number} */ feet, /** @type {number} */ k, eyes = false) => { const S = c.P(480, 270); bedOf(S, feet); if (k >= 0) hump(S, k); if (eyes) S.box('W', 246, 200, 2, 2).box('W', 262, 202, 2, 2); if (c.lit < 0) S.flip(); return [{ p: S, z: 0.05 }]; }, two = pic(2, -1), three = pic(3, -1);
    return { before: (f) => (f < -46 ? two : three), steps: [pic(2, 0), pic(2, 1), pic(2, 2), pic(2, 2, true)] };
  },
  post(c) {
    const S = (/** @type {number} */ k) => { const q = c.P(480, 270); postAt(q, 448, 32, c.outdoor); if (k >= 0) poster(q, k); else q.chunk(2); if (c.s < 0) q.flip(); return [{ p: q, z: 0.05 }]; }; return { before: S(-1), steps: [S(0), S(1), S(2)] };
  },
  windows(c) {
    // only what is whole in the picture; a pane cut by its edge, or a small one, stays black
    const whole = (/** @type {any} */ m) => m.x - m.w / 2 > -4 && m.x + m.w / 2 < c.w + 4, M = [...c.marks].filter((m, i, L) => !L.slice(0, i).some((q) => Math.abs(q.x - m.x) < (q.w + m.w) * 0.25)).sort((a, b) => b.w * b.h - a.w * a.h).slice(0, 6), rect = (/** @type {any} */ m) => [m.x - m.w / 2 + 2, m.y - m.h / 2 + 2, m.x + m.w / 2 - 2, m.y + m.h / 2 - 2].map(Math.round);
    const good = M.filter((m) => whole(m) && m.w >= 24 && m.h >= 30), pairs = good.filter((m) => m.w >= 44 && m.h >= 50).slice(0, 2).sort((a, b) => a.x - b.x), look = (/** @type {number} */ x) => Math.sign(c.who.x - x) || 1;
    /** the eyes, by what there is: two large windows, one each · neighbours, one eye across all of them · one window, and only the lower lid of it */
    const E = /** @type {{ on: any[], cx: number, cy: number, u: number, n: number }[]} */ ([]);
    if (pairs.length === 2 && pairs[0].w * pairs[0].h > pairs[1].w * pairs[1].h * 0.5 && pairs[1].w * pairs[1].h > pairs[0].w * pairs[0].h * 0.5) for (const [i, m] of pairs.entries()) { const n = i ? -1 : 1, u = Math.min(m.w * 0.72, m.h * 0.78); E.push({ on: [m], cx: m.x - n * m.w * 0.14, cy: m.y + m.h * 0.06, u, n }); }
    else {
      const first = [...good].sort((a, b) => Math.abs(a.x - (c.through?.x ?? c.w / 2)) - Math.abs(b.x - (c.through?.x ?? c.w / 2)))[0] ?? M[0], next = first ? good.filter((m) => m !== first && Math.abs(m.x - first.x) < (m.w + first.w) * 0.85 && Math.abs(m.y - first.y) < 12).sort((a, b) => Math.abs(a.x - first.x) - Math.abs(b.x - first.x))[0] : null;
      if (first && next) { const L = [first, next].sort((a, b) => a.x - b.x), a = L[0].x - L[0].w / 2, b = L[1].x + L[1].w / 2; E.push({ on: L, cx: (a + b) / 2 + 4, cy: first.y, u: Math.min((b - a) * 0.56, first.h * 0.9), n: c.s }); } else if (first) E.push({ on: [first], cx: first.x - c.s * first.w * 0.12, cy: first.y - first.h * 0.3, u: Math.max(first.w * 0.66, 30), n: -c.s });
    }
    const pane = (/** @type {any} */ m, /** @type {number} */ k) => {
      const S = c.P(c.w, c.h).from(Math.round(m.x) + 3), q = rect(m), e = E.find((v) => v.on.includes(m));
      if (k && e) paneEye(S, e.on.map(rect), e.cx, e.cy, e.u, e.n, k > 1, look(e.cx) * 0.9); else S.box('K', q[0], q[1], q[2] - q[0], q[3] - q[1]); if (k && !e && whole(m)) cut(S, '0', [q[0], q[1] + (q[3] - q[1]) * 0.4, q[2], q[1] + (q[3] - q[1]) * 0.2, q[2], q[3], q[0], q[3]], 'K', 1.4);
      if (m.w > 50) S.chunk(2); for (let y = 0; y < c.h; y++) for (let x = 0; x < c.w; x++) if (S.get(x, y) >= 0 && (x < q[0] || x >= q[2] || y < q[1] || y >= q[3])) S.C[y * c.w + x] = -1;
      // the bars of the window stand before all of it
      const n = m.w > 50 ? 2 : 1, r = m.h > 60 ? 2 : 1; for (let j = 1; j <= n; j++) S.box('B', q[0] + ((q[2] - q[0]) * j) / (n + 1) - 1, q[1], 2, q[3] - q[1]); for (let j = 1; j <= r; j++) S.box('B', q[0], q[1] + ((q[3] - q[1]) * j) / (r + 1) - 1, q[2] - q[0], 2); return { p: S, z: m.z - 0.003 }; };
    return { steps: [0, 1, 2].map((k) => M.map((m) => pane(m, k))) };
  },
  trunks(c) {
    const ox = Math.round(Math.max(140, Math.min(340, c.who.x)) - 262), oy = Math.round(c.who.y - 216), turn = c.seed & 1, T = (/** @type {number[]} */ p) => (turn ? p.map((v, i) => (i % 3 ? v : 524 - v)) : p), e = turn ? -1 : 1;
    const pic = (/** @type {number} */ k) => { const S = c.P(480, 270).at(ox, oy), p = k < 0 ? STRAIGHT : BENT[Math.min(1, k)]; for (const q of PLAIN) leg(S, -e, T(q), 6, false); leg(S, e, T(p[1]), 4, k > 0); leg(S, -e, T(p[0]), 3, k > 0); if (k >= 0) { const at = (/** @type {number} */ v) => (turn ? 524 - v : v); knee(S, at(k ? 148 : 167), k ? 90 : 96, -e); knee(S, at(k ? 304 : 317), k ? 114 : 116, e); } S.at(); return { p: S, z: 0.42 }; };
    // the hair in uneven clumps, off the middle; the longest end reaches his hat, and the lamp finds the two lowest ends
    const hair = c.P(480, 270).from(31), X = c.who.x - e * 8, low = c.who.y - c.who.size * 1.0; strands(hair, 'K', X, -4, [[-52, low * 0.5, 7], [-38, low * 0.72, 11], [-17, low * 0.9, 12], [e * 8, low + 3, 10], [24, low * 0.62, 12], [43, low * 0.44, 6]]); strands(hair, 'A', X, -4, [[-36, low * 0.5, 4], [e * 9, low * 0.8, 4]]); strands(hair, 'g', X, low * 0.62, [[-15, low * 0.25, 3], [e * 9, low * 0.34, 3]]); hair.chunk(2);
    return { before: [pic(-1)], steps: [[pic(0)], [pic(1)], [pic(1), { p: hair, z: 0.405 }]] };
  },
  hair(c) {
    const x = hairAt(c.s, c.w, c.who?.x), pic = (/** @type {number} */ dy, /** @type {number} */ sw, eye = false) => { const S = c.P(c.w, c.h); hanging(S, c.lit > 0 ? x : c.w - x, dy, sw, eye); if (c.lit < 0) S.flip(); return [{ p: S, z: 0.07 }]; };
    const ends = pic(-170, 4), moved = pic(-170, 12);
    return { before: (f) => (f > -40 && f < -28 ? moved : ends), steps: [pic(-60, 16), pic(22, -8, true), pic(26, 2, true)] };
  },
  backbend(c) {
    // the same man from behind as he was, in his own clothes, and nothing else of him has moved
    const x = c.X(0.72), G = Math.round(c.who.y), size = Math.round(c.who.size), B = c.still(c.mate, size).dots({ heading: BACK }), z = c.who.z + 0.004, k = size / 62, floor = (/** @type {number} */ w, a = 0.5) => { const S = c.P(c.w, c.h); S.poly('K', [x - w, G - 1, x - w * 0.6, G - 4, x + w * 0.6, G - 4, x + w, G, x + w * 0.6, G + 3, x - w * 0.6, G + 3], null, 1); return { p: S, z: z + 0.002, a }; }, L = (/** @type {any} */ p) => ({ p, z, raw: true, mat: B.mat });
    const still = c.P(c.w, c.h), bent = c.P(c.w, c.h), face = c.P(c.w, c.h); backward(still, B, x, G, false); const neck = backward(bent, B, x, G, true); face.poly('2', [x - 4 * k, neck - 1, x + 4 * k, neck - 1, x + 3 * k, neck + 3, x - 3 * k, neck + 3], null, 0); const hair = (() => { const L = [...B.C.subarray(0, B.w * 7)].filter((v) => v >= 0).map(lum); return L.reduce((a, b) => a + b, 0) / (L.length || 1) > 90 ? 'C' : 'K'; })(); inverted(face, x, neck + 1, k, c.lit, hair);
    // and then so, a third larger, turned to him
    const K = k * 1.3, s = Math.sign(c.who.x - x) || -1, over = c.P(c.w, c.h), head = c.P(c.w, c.h); bridge(over, x, G + 6, K, s, clothOf(B, 0.28, 0.42), clothOf(B, 0.62, 0.8), c.lit); const hx = x + s * 32 * K, hy = G + 6 - 33 * K; head.poly('1', [x + s * 24 * K, hy - 2 * K, x + s * 30 * K, hy - 4 * K, hx + s * 3 * K, hy + 2 * K, hx - s * 3 * K, hy + 3 * K], null, 0); inverted(head, hx, hy, K * 0.95, c.lit, hair);
    return { before: [floor(14), L(still)], steps: [[floor(14), L(bent), { p: face, z: z - 0.003 }], [{ ...floor(56), z: z + 0.002 }, L(over), { p: head, z: z - 0.003 }]] };
  },
  glass_grown(c) {
    // the pane as it is made (things/indoor.js): 18 x 43 under an arch. Nothing but what is in it
    const m = c.through, k = m.h / 58, fl = m.y + m.h / 2, x0 = Math.round(m.x - 9 * k), x1 = Math.round(m.x + 9 * k), y0 = Math.round(fl - 54 * k), y1 = Math.round(fl - 8 * k), inside = (/** @type {number} */ x, /** @type {number} */ y) => y >= y0 && y < y1 && Math.abs(x + 0.5 - (x0 + x1) / 2) <= (x1 - x0) / 2 - Math.max(0, y0 + 4 * k - y) * 0.75;
    const mark = (/** @type {number} */ size, /** @type {any} */ q, /** @type {number} */ down) => { const S = c.P(c.w, c.h), B = c.still(c.who.role, Math.round(size)).dots(q); for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) if (inside(x, y)) S.put(x, y, x - x0 < (y1 - y) * 0.25 - 4 ? 'A' : 'K');
      // he is one tone darker in it than he is
      S.lay(B, m.x, y1 + down, (_u, _v, v) => (v < 256 ? v : dull(v, 0.95))); for (let y = 0; y < c.h; y++) for (let x = 0; x < c.w; x++) if (S.get(x, y) >= 0 && !inside(x, y)) S.C[y * c.w + x] = -1; return { S, B }; };
    const pane = (/** @type {number} */ size, /** @type {any} */ q, /** @type {any} */ up, n = 0) => { const H = c.still(c.who.role, Math.round(size)).dots(q).head, down = Array.isArray(up) ? Math.round(y0 - y1 - H[1] + H[2] * up[0]) : up; const { S, B } = mark(size, q, down), E = c.P(c.w, c.h), out = [{ p: S, z: m.z - 0.004, raw: true, mat: B.mat }], [hx, hy, r] = B.head, X = Math.round(m.x + hx), Y = Math.round(y1 + down + hy);
      if (q.heading === FRONT) { const e = Math.max(1, Math.round(r * 0.28)); for (const d of [-1, 1]) if (inside(X + d * r * 0.42, Y)) E.box('K', X + d * r * 0.42 - e / 2, Y - 1, e, e + 1); }
      // three fingers over the frame, on our side of it, unequal
      const e = c.s > 0 ? x0 : x1, d = c.s > 0 ? 1 : -1; for (let i = 0; i < n; i++) { const l = [5, 7, 6, 4][i], y = y0 + Math.round(21 * k) + i * 4 + (i > 2 ? 1 : 0); E.box('3', d > 0 ? e - 3 : e + 3 - l, y, l, 3).box('4', d > 0 ? e - 3 : e + 3 - l, y, l - 2, 1).box('1', d > 0 ? e - 3 + l - 1 : e + 3 - l, y + 1, 1, 2); } out.push({ p: E, z: m.z - 0.007 }); return out; };
    const own = Math.round(c.who.size * 0.84), low = Math.round(own * 0.06), side = { heading: c.who.dir * Math.sign(c.who.x - m.x || 1) > 0 ? BACK : SIDE, nod: 0.35 }; void side;
    // (in brackets: where the middle of the head is under the top of the frame, in radii: whole, then cut off at the eyes)
    return { before: pane(own, { heading: SIDE, nod: 0.3 }, low), steps: [pane(own, { heading: FRONT }, low), pane(Math.round(own * 1.3), { heading: FRONT, tilt: 0.12 }, [1.1]), pane(Math.round(own * 1.8), { heading: FRONT, tilt: 0.12 }, [0.25], 4)] };
  },
  beast(c) {
    // drawn, not enlarged: head, neck and one shoulder out of the lower corner, the head held lower than the shoulder, on a neck that is too long
    const q = c.beasts.find((b) => b.threat) ?? c.beasts[0], hoofed = /^(goat|sheep|cow|bull|horse|deer|doe)$/.test(q.kind), pic = (/** @type {number} */ k) => { const S = c.P(480, 270).at([96, 34, 0][k], [26, 8, 0][k]).from(17); (hoofed ? grazer : hunter)(S, q.kind); S.at(); if (c.s < 0) S.flip(); S.chunk(2); return S; };
    const at = (/** @type {number} */ k) => { const S = pic(k), e = hoofed ? [306, 136] : [300, 158], x = e[0] + [96, 34, 0][k], y = e[1] + [26, 8, 0][k], X = c.s < 0 ? 480 - x - 6 : x; if (k) S.box('K', X - 4, y - 4, 14, 10).box('t', X - 2, y - 2, 10, 6).box('K', hoofed ? X : X + 2, hoofed ? y : y - 2, hoofed ? 6 : 2, hoofed ? 2 : 6); return [{ p: S, z: 0.05 }]; };
    return { steps: [at(0), at(1), at(2)] };
  },
  same_one(c) {
    // somebody of the house in a dark doorway, as often before. Then her head leans round the jamb; and over it the same head; and over that
    const m = c.through, toward = Math.sign(c.who.x - m.x) || 1, d = Math.abs(c.who.x - m.x) - m.w / 2 < 44 ? -toward : toward, floor = Math.round(m.y + m.h / 2), x0 = Math.round(m.x - m.w / 2) + 2, x1 = Math.round(m.x + m.w / 2) - 2, top = Math.round(m.y - m.h / 2) + 2, role = STAFF[c.place] ?? 'nurse', size = Math.round(m.h * 0.86), jamb = d > 0 ? x1 : x0, z = m.z - 0.004;
    const dark = () => { const S = c.P(c.w, c.h); S.box('K', x0, top, x1 - x0, floor - top); return S; }, one = c.still(role, size).dots({ heading: FRONT }), big = c.still(role, Math.round(size * 1.16)).dots({ heading: FRONT, tilt: d * 0.3 }), r = big.head?.[2] ?? 6, hy = big.head?.[1] ?? -size;
    const first = dark(); first.lay(one, m.x - d * 2, floor - 1, (_u, _v, v) => dull(v, 0.85), [x0, top, x1, floor]);
    const gap = Math.min(Math.round(r * 2.5), Math.floor((m.h - 20) / 3)), pic = (/** @type {number} */ n) => {
      const S = dark(), E = c.P(c.w, c.h); for (let i = n - 1; i >= 0; i--) {
        // (each leans out farther than the one under it; head and shoulder, and then the dark)
        const X = jamb + d * (i * 6 - 4), Y = floor - 20 - i * gap; S.lay(big, X, Y - hy, (_u, v, q) => (big.y + v > hy + r * (i ? 2.5 : 9) ? -1 : dull(q, 0.92)), [0, 0, c.w, floor - 1]); if (i < n - 1) S.box('K', d > 0 ? x0 : X + 4, Y + Math.round(r * 1.1), d > 0 ? X - x0 - 4 : x1 - X - 4, 3);
        const e = r > 6 ? 2 : 1, hx = X + (big.head?.[0] ?? 0); for (const q of [-1, 1]) E.box('K', hx + q * r * 0.42 - e / 2, Y, 2, 2);
      }
      return [{ p: S, z, raw: true, mat: big.mat }, { p: E, z: z - 0.002 }]; };
    return { before: [{ p: first, z, raw: true, mat: one.mat }], steps: [pic(1), pic(2), pic(3)] };
  },
  stands_up(c) {
    const q = c.beasts.find((b) => b.threat) ?? c.beasts[0], T = coatOf(q.B), h = Math.max(c.who ? c.who.size * 1.12 * q.k : 0, 30), s = q.dir, L = c.lit, x = Math.max(c.w * 0.2, Math.min(c.w * 0.8, q.x));
    const pic = (/** @type {number} */ k) => { const S = c.P(c.w, c.h).from(3), E = c.P(c.w, c.h); let eyes; if (!k) eyes = frontal(S, q, T, L); else eyes = upright(S, T, x - (k < 2 ? s * h * 0.16 : 0), q.y, h, k < 2 ? 0.45 : 1, s, L, q.kind); for (const [a, b] of eyes) E.box('E', a, b, k ? 2 : 1, k ? 2 : 1); const z = k ? Math.min(q.z, 0.39) : q.z; return [{ p: S, z, raw: true, mat: q.B.mat }, { p: E, z: z - 0.003 }]; };
    return { steps: [pic(0), pic(1), pic(2)] };
  },
  herd(c) {
    // the one that stands has its place in the back row, near the middle
    const row = [...c.beasts].sort((a, b) => b.z - a.z), back = row.filter((q) => q.z > row[0].z - 0.02).sort((a, b) => Math.abs(a.x - c.w * 0.5) - Math.abs(b.x - c.w * 0.5))[0], pale = /sheep|goat/.test(row[0]?.kind ?? '') ? ['E', 'D'] : ['D', 'C'];
    const pic = (/** @type {boolean} */ tall) => c.beasts.flatMap((q) => { const S = c.P(c.w, c.h).from(3), E = c.P(c.w, c.h), T = coatOf(q.B), up = tall && q === back, eyes = up ? upright(S, T, q.x, q.y, Math.max(50, (c.who?.size ?? 62) * 1.1) * q.k, 1, q.dir, c.lit, q.kind) : frontal(S, q, T, c.lit);
      // the faces are what is pale of them: two dots each look at us
      const [a, b] = eyes, x = Math.round((a[0] + b[0]) / 2), w = Math.max(5, Math.round(6 * q.k)), h = w + 1; E.box(pale[0], x - (w >> 1), a[1] - 2, w, h - 2).box(pale[0], x - (w >> 1) + 1, a[1] + h - 4, w - 2, 2).box(pale[1], c.lit > 0 ? x - (w >> 1) : x + w - (w >> 1) - 1, a[1] - 1, 1, h - 3); E.box('K', x - (w >> 1) + 1, a[1], 1, 2).box('K', x + w - (w >> 1) - 2, a[1], 1, 2);
      return [{ p: S, z: q.z, raw: true, mat: q.B.mat }, { p: E, z: q.z - 0.003 }]; });
    return { steps: [[], pic(false), pic(true)] };
  },
  coat_feet(c) {
    // the coat hangs to 16 units over the floor (things/indoor.js). Under it two bare feet side by side, toes to us, a little too large
    const m = c.through, k = Math.max(0.8, m.k), x = Math.round(m.x - 5 * k), y = Math.round(m.y + m.h / 2), S = c.P(c.w, c.h), D = c.P(c.w, c.h), P = (/** @type {number[]} */ ...p) => p.map((v, i) => (i & 1 ? y + v * k : x + v * k));
    for (const d of [-1, 1]) { const [a, b, e] = d === c.lit ? ['4', '5', '3'] : ['3', '4', '2']; S.poly(a, P(d * 2, -19, d * 6.4, -19, d * 6.2, -8, d * 8.6, -2, d * 9.4, 3, d * 8, 5, d * 1.4, 5, d * 1, 0, d * 2, -7), null, 0).poly(e, P(d * 2, -19, d * 3.4, -19, d * 3.4, -7, d * 2.4, 0, d * 1, 0, d * 2, -7), null, 0).poly(b, P(d * 2, 1, d * 8.6, 0, d * 9.2, 3, d * 8, 5, d * 1.4, 5), null, 0); S.box('2', x + (d > 0 ? 2 : -8.6) * k, y + 5 * k - 1, 6.6 * k, 1); for (const t of [3.4, 4.8, 6, 7.2]) S.box('2', x + d * t * k, y + 4 * k, 1, 1); }
    // the hem right above them, ragged; and the hard shadow of both on the floor
    S.poly('A', P(-8, -22, 10, -22, 10, -15, 7, -17, 5, -14, 2, -17, -1, -14, -4, -17, -6, -15, -8, -16), null, 0); for (const d of [-1, 1]) D.poly('K', P(d * 1, 4, d * 9, 4, d * 9 - c.lit * 12, 9, d * 1 - c.lit * 12, 9), null, 0);
    return { steps: [[], [{ p: D, z: m.z - 0.002, a: 0.6 }, { p: S, z: m.z - 0.004 }]] };
  },
  chair_taken(c) {
    // his back is straight, his head is bowed too far, and he is a size too large for the chair
    const m = c.through, B = c.still(c.mate, Math.round(70 * m.k)).dots({ heading: BACK, pose: 'sit', nod: 0.2 }), S = c.P(c.w, c.h), edge = (/** @type {number} */ u, /** @type {number} */ v) => { const x = u + c.lit; return x < 0 || x >= B.w || B.C[v * B.w + x] < 0; }; const neck = B.head[1] + B.head[2] * 0.55, hx = m.x + B.head[0], r = B.head[2], ny = m.y + m.h / 2 + neck + r * 0.7; S.lay(B, m.x, m.y + m.h / 2, (u, v, q) => (B.y + v < neck ? -1 : edge(u, v) ? 'D' : 'KKABBC'[Math.max(0, Math.min(5, Math.floor(lum(q) / 62)))]));
    // from behind there is a nape, and the head hangs in front of it
    S.poly('A', [hx - r * 0.95, ny + 2, hx - r * 0.85, ny - r * 0.5, hx - r * 0.3, ny - r * 0.95, hx + r * 0.3, ny - r * 0.95, hx + r * 0.85, ny - r * 0.5, hx + r * 0.95, ny + 2], null, 0).stroke('C', [hx + c.lit * r * 0.2, ny - r * 0.95, 1, hx + c.lit * r * 0.8, ny - r * 0.5, 1, hx + c.lit * r * 0.9, ny + 1, 1]).box('B', hx, ny - r * 0.5, 1, 1).box('B', hx, ny + 1, 1, 1);
    return { steps: [[], [{ p: S, z: Math.min(m.z - 0.006, 0.39) }]] };
  },
  all_doors(c) {
    const M = c.marks.filter((m, i, L) => m.w > 12 && m.h > 26 && !L.slice(0, i).some((q) => Math.abs(q.x - m.x) < 12)), shut = c.through && M.length ? [...M].sort((a, b) => Math.abs(a.x - c.through.x) - Math.abs(b.x - c.through.x))[0] : M[0], away = shut && c.who.x < shut.x ? 1 : -1, one = [...M].filter((m) => m !== shut).sort((a, b) => b.w * b.h - a.w * a.h)[0];
    const pic = (/** @type {number} */ q, low = false) => M.map((m) => {
      const S = c.P(c.w, c.h), x0 = Math.round(m.x - m.w / 2), x1 = Math.round(m.x + m.w / 2), top = Math.round(m.y - m.h / 2), fl = Math.round(m.y + m.h / 2), e = m.x < shut.x ? -1 : 1;
      // the one that stays shut: a handle that can be seen, on the side where he is not before it
      if (m === shut) { const x = Math.round(m.x + away * m.w * 0.24), y = Math.round(m.y + m.h * 0.06), d = low ? 4 : 0; S.box('K', x - 5, y + 2, 11, 3 + d).box('C', x + (away > 0 ? 3 : -5), y - 4, 3, 10).box('E', x - 5, y, 9, 2); if (low) S.box('C', x - 5, y, 9, 2).box('K', x - 5, y, 7, 2).box('E', x + (away > 0 ? 1 : -3), y, 3, 2).box('E', x - (away > 0 ? 3 : -1), y + 2, 3, 2).box('E', x - (away > 0 ? 6 : -4), y + 4, 4, 2); return { p: S, z: m.z - 0.004 }; }
      const a = Math.max(5, Math.round(m.w * 0.36)) + q, h = e > 0 ? x1 - 2 : x0 + 2; S.box('K', x0 + 3, top + 3, x1 - x0 - 6, fl - top - 3);
      // its leaf stands out into the room, hinged on the far side, at the same angle as all the others
      S.poly('C', [h, top + 2, h - e * a, top - 2, h - e * a, fl + 4, h, fl], null, 0).poly('B', [h - e * 3, top + 10, h - e * (a - 3), top + 8, h - e * (a - 3), m.y - 4, h - e * 3, m.y - 4], null, 0).poly('D', [h - e * a, top - 2, h - e * (a - 2), top - 2, h - e * (a - 2), fl + 4, h - e * a, fl + 4], null, 0).box('E', h - e * (a - 4) - 1, m.y + 4, 2, 2);
      // in one of them the lamp finds the edge of something low
      if (m === one && !q) { const X = (x0 + x1) / 2 - e * 2; S.box('2', X - e * 3, fl - 3, 6, 2).box('3', X + e * 2, fl - 3, 2, 2).box('1', X - 1, fl - 19, 2, 10).box('2', X, fl - 10, 2, 3); } return { p: S, z: m.z - 0.004 };
    }), strips = { p: c.P(c.w, c.h), z: 0.9, a: 0.55 };
    // out of each a strip of light falls on the floor, and all of them point at him
    for (const m of M) if (m !== shut) { const fl = m.y + m.h / 2, d = Math.sign(c.who.x - m.x) || 1, w = m.w * 0.34, far = Math.min(70, Math.abs(c.who.x - m.x) * 0.6); strips.p.poly('C', [m.x - w, fl + 1, m.x + w, fl + 1, m.x + w * 1.4 + d * far, fl + 24, m.x - w * 1.2 + d * far, fl + 24], null, 0.6); strips.z = Math.min(strips.z, m.z - 0.002); }
    strips.p.chunk(2); return { steps: [[...pic(4), strips], [...pic(2), strips], [...pic(0), strips], [...pic(0, true), strips]] };
  },
  stern_down(c) {
    const q = c.boat, B = q.B, e = q.dir, pic = (/** @type {number} */ k, wet = false) => { const S = c.P(c.w, c.h), E = c.P(c.w, c.h), a = q.hull[0], b = q.hull[1], mid = (a + b) / 2, half = (b - a) / 2 || 1, dy = (/** @type {number} */ x) => Math.round((-e * (x - mid) * k) / half + k * 0.3); const M = c.P(c.w, c.h); for (const [D, to, one] of [[B, S, false], [q.rider, M, true]]) for (let v = 0; D && v < D.h; v++) for (let u = 0; u < D.w; u++) { const col = D.C[v * D.w + u]; if (col < 0) continue; const x = q.x + D.x + u, y = q.y + D.y + v + dy(one ? q.x + D.x + D.w / 2 : x); if (y < q.line + (e * (x - mid) < 0 ? 0 : 1)) to.put(x, y, col); } const X = mid - e * half * 0.9; if (wet) { const x = mid - e * half * 0.56, y = q.seat + dy(x); E.box('K', x - 7, y, 14, 3).box('E', x - 3, y, 4, 1).box('D', x - e * 5, y + 4, 1, 2).box('D', x + e * 2, y + 6, 1, 2); } for (const [n, w, y] of [[0, 11, -2], [1, 19, 1], [2, 29, 4]]) { E.box(n ? 'C' : 'D', X - w, q.line + y, w - 3, 1).box(n ? 'C' : 'E', X + 2, q.line + y, w - 6 + n * 2, 1); } return [{ p: S, z: q.z, raw: true, mat: B.mat }, { p: M, z: q.z - 0.002, raw: true, mat: q.rider?.mat }, { p: E, z: q.z - 0.004 }]; };
    return { steps: [pic(5), pic(11), pic(9), pic(9, true)] };
  },
  knock_inside(c) {
    const m = c.through, x = Math.round(m.x), y = Math.round(m.y), h = Math.max(20, Math.min(44, m.h * 0.42)), T = c.T(), lock = (/** @type {number} */ d, /** @type {number} */ gap) => { const S = c.P(c.w, c.h); if (gap) S.box('K', x - 1, y - h * 0.6, gap, h).box('D', x - 1 + (c.lit > 0 ? -1 : gap), y - h * 0.6, 1, h);
      // the hasp, and the lock that hangs from it: it swings as one piece, its foot farther than its bow
      S.box('K', x - 8, y - 4, 17, 5).box('C', x - 7, y - 4, 15, 3).box('D', x - 7, y - 4, 15, 1); const q = Math.round(d / 2); S.box('D', x - 2 + q, y, 1, 4).box('C', x + 2 + q, y, 1, 4); for (let j = 0; j < 7; j++) { const o = Math.round(d * (0.55 + j * 0.075)); S.box('K', x - 5 + o, y + 4 + j, 11, 1).box('D', x - 4 + o, y + 4 + j, 9, 1).box(j === 0 ? 'E' : c.lit > 0 ? 'E' : 'D', x + 3 + o, y + 4 + j, 2, 1); if (j > 1 && j < 5) S.box('K', x + o, y + 4 + j, 1, 1); } return [{ p: S, z: m.z - 0.005 }]; };
    return { before: lock(0, 0), steps: [lock(5, 2), lock(-5, 1), lock(4, 0), lock(-3, 0), lock(2, 0), lock(0, 0)], zl: m.z - 0.006, live: (f) => (f < 0 ? [] : dust(x, y - h * 0.6, m.y + m.h / 2, f, 3, [T[4], T[5]], 14)) };
  },
  struck(c) {
    // the thing moves by itself (episode.js); here is what comes off it: splinters out of the frame by the latch, dust out of its upper edge, and what then lies there
    const m = c.through, T = c.T(), d = m.side ?? 1, soft = /window|glass/.test(m.kind ?? m.id ?? ''), car = /car|van|truck|jeep|pickup|bus|boat|canoe|ferry|hull/.test(m.kind ?? m.id ?? ''), x0 = Math.round(m.x - m.w / 2), x1 = Math.round(m.x + m.w / 2), top = Math.round(m.y - m.h / 2), fl = Math.round(Math.max(m.floor ?? 0, m.y + m.h / 2)), ex = d > 0 ? x1 - 3 : x0 + 2, ly = Math.round(m.y + m.h * 0.08), k = Math.max(1, Math.min(2, Math.round(m.k ?? 1)));
    const crack = (/** @type {number} */ n) => { const S = c.P(c.w, c.h); if (car || !n) return []; if (soft) { const cx = Math.round(m.x + d * m.w * 0.08), cy = Math.round(m.y - m.h * 0.04); for (const [a, l] of [[0.4, 0.42], [1.7, 0.3], [2.6, 0.44], [3.9, 0.3], [5.1, 0.4]]) { const r = Math.min(m.w, m.h) * l * Math.min(1, n / 2); S.poly('E', [cx, cy, cx + Math.cos(a) * r * 0.55 + 1, cy + Math.sin(a) * r * 0.55, cx + Math.cos(a + 0.16) * r, cy + Math.sin(a + 0.16) * r, cx + Math.cos(a) * r * 0.5, cy + Math.sin(a) * r * 0.5 + 2], null, 0); } S.box('K', cx - 2, cy - 2, 4, 4); return [{ p: S, z: m.z - 0.004 }]; }
      // (the frame splits at the strike plate: pale wood, a dark split, the plate hangs by one screw)
      const h = [0, 9, 17, 21, 21][n] * k; S.poly('K', [ex, ly - h * 0.7, ex + d * 3, ly - h * 0.2, ex + d * 2, ly + h * 0.5, ex - d, ly + h * 0.6, ex, ly], null, 0); S.box('y', Math.min(ex + d, ex + d * 2), ly - Math.round(h * 0.5), 2, Math.round(h * 0.45)).box('z', ex + d * 2, ly - Math.round(h * 0.2), 1, Math.round(h * 0.5)).box('y', ex, ly + Math.round(h * 0.3), 1, Math.round(h * 0.25)); if (n > 1) S.box('K', ex - d * 3 - 1, ly + 2, 4, 6).box('D', ex - d * 3 - 1, ly + 1 + (n > 2 ? 2 : 0), 3, 5); return [{ p: S, z: m.z - 0.004 }]; };
    // chips and dust: flat dots that fly, fall, and stay where they fell
    const rnd = (/** @type {number} */ i, /** @type {number} */ q) => hand(i, q, 41), pal = soft ? [T[6], T[5], T[4]] : car ? [T[3], T[4]] : [c.G.y, c.G.z, c.G.x], chips = Array.from({ length: car ? 6 : 13 }, (_, i) => ({ x: soft ? m.x + (rnd(i, 1) - 0.5) * m.w * 0.6 : ex, y: soft ? m.y + (rnd(i, 2) - 0.5) * m.h * 0.4 : car ? fl - 8 : ly + (rnd(i, 2) - 0.5) * 24 * k, vx: (soft || car ? (rnd(i, 3) - 0.5) * 5 : -d * (1 + rnd(i, 3) * 3.6)), vy: -1 - rnd(i, 4) * 2.4, w: rnd(i, 5) > 0.5 ? 3 : 2, h: rnd(i, 6) > 0.75 ? 2 : 1, c: pal[i % pal.length], f: fl + 2 + Math.round(rnd(i, 7) * 10) }));
    const live = (/** @type {number} */ f) => (f < 0 ? [] : [...chips.map((q) => { const land = (-q.vy + Math.sqrt(q.vy * q.vy + 2 * 0.42 * Math.max(0, q.f - q.y))) / 0.42, t = Math.min(f + 1, land); return [Math.round(q.x + q.vx * t), Math.round(t < land ? q.y + q.vy * t + 0.21 * t * t : q.f), q.w * (k > 1 ? 2 : 1), q.h * (k > 1 ? 2 : 1), q.c]; }), ...[0.16, 0.5, 0.82].flatMap((u, i) => dust(x0 + (x1 - x0) * u, top + 2, fl, f - i, i * 3 + 2, [T[5], T[4]], [9, 14, 8][i]))]);
    return { steps: [crack(1), crack(2), crack(3), crack(4), crack(4)], zl: Math.max(0.02, m.z - 0.008), live };
  },
  dead_phone(c) {
    const m = c.through, e = c.lit, k = Math.max(0.8, m.k), x = Math.round(m.x + e * m.w * 0.3), y = Math.round(m.y + m.h * 0.4), fl = Math.round(Math.max(c.ground - 17, m.y + m.h / 2)), S = c.P(c.w, c.h);
    // the cord comes down from it in curls and ends in the air, cut slantwise; what it belonged to lies on the floor under it
    const end = Math.min(fl - 12, y + Math.round(24 * k)), curl = (/** @type {string} */ q, /** @type {number} */ o) => { for (let v = y, i = 0; v < end; v += 3, i++) S.box(q, x + o + (i & 1 ? 2 : -1), v + o, 4, 2).box(q, x + o + (i & 1 ? 0 : 1), v + o + 2, 3, 1); }; curl('B', 1); curl('K', 0);
    S.box('K', x, end, 4, 2).box('5', x, end + 2, 1, 2).box('6', x + 2, end + 1, 1, 2);
    for (let i = 0; i < 9; i++) S.box('K', x + e * (3 + i * 3), fl - (i & 1), 3, 2); S.box('K', x - e, fl - 2, 4, 2).box('5', x - e * 4, fl - 3, 2, 1).box('6', x - e * 4, fl - 1, 2, 1);
    return { steps: [[], [{ p: S, z: m.z - 0.004 }]] };
  },
  steps_overhead(c) {
    const X = c.who.x, falls = [[-103, c.X(0.92)], [-84, c.X(0.8)], [-55, c.X(0.69)], [-29, X + (c.X(0.69) - X) * 0.45], [0, X + c.s * 5]], tones = [c.T()[6], c.T()[5]], S = c.P(c.w, c.h), y = c.who.y; S.poly('C', [X - 16, y + 2, X - 6, y, X + 12, y, X + 20, y + 2, X + 8, y + 4, X - 10, y + 4], null, 0).box('E', X + 2, y + 1, 8, 1).box('D', X - 9, y + 2, 6, 1).box('E', X - c.who.dir * 3 - 2, y - c.who.size * 0.99, 5, 1).box('E', X - 5, y - c.who.size * 0.78, 3, 1).box('E', X + 2, y - c.who.size * 0.79, 3, 1);
    return { steps: [[], [{ p: S, z: 0.37 }]], zl: 0.3, live: (f) => falls.flatMap(([at, x], i) => (f >= at ? [...dust(x, 4, y, f - at, i * 5 + 1, tones, 20 + i * 5), ...dust(x + 3, 2, y, f - at - 3, i * 5 + 2, tones, i > 2 ? 26 : 10)] : [])) };
  },
  crow(c) {
    // out of what we were watching, across half the picture, one wing stroke a picture
    const d = (c.through?.x ?? c.X(0.72)) > c.who.x ? -1 : 1, x0 = c.through?.x ?? c.X(0.72), y0 = c.through ? c.through.y - c.through.h * 0.2 : c.who.y - 44, n = 5, T = c.T(), at = (/** @type {number} */ k) => [x0 + d * k * c.w * 0.125, y0 - [0, 16, 27, 40, 58][k]];
    const pic = (/** @type {number} */ k) => { if (k >= n) return []; const S = c.P(c.w, c.h), [x, y] = at(k); bird(S, x, y, d, k); const out = [{ p: S, z: 0.2 }], near = Math.abs(x - c.who.x) < 44; if (near) { const D = c.P(c.w, c.h); D.poly('K', [c.who.x - 10, c.who.y - c.who.size * 0.86, c.who.x + 9, c.who.y - c.who.size * 0.98, c.who.x + 10, c.who.y - c.who.size * 0.5, c.who.x - 9, c.who.y - c.who.size * 0.36], null, 0); out.push(/** @type {any} */ ({ p: D, z: 0.36, a: 0.5 })); } return out; };
    const tail = () => { const S = c.P(c.w, c.h), m = c.through, x = m.x - d * m.w * 0.3, y = m.y - m.h / 2 + 2; S.poly('K', [x, y - 3, x - d * 12, y - 8, x - d * 13, y - 4, x - d * 2, y + 1], null, 0).stroke('C', [x, y - 4, 1, x - d * 12, y - 8, 1]); return [{ p: S, z: m.z - 0.004 }]; };
    return { before: c.through ? tail() : [], steps: [0, 1, 2, 3, 4, 5].map(pic), zl: 0.2, live: (f) => (f < 3 ? [] : [0, 1].flatMap((i) => { const t = f - 3 - i * 7, fy = y0 - 18 + t * 0.75, fx = x0 + d * (34 + i * 34) + Math.round(7 * Math.sin(t / 7 + i * 2)), b = Math.sin(t / 7 + i * 2) > 0 ? 1 : 0; return t < 0 || fy > c.who.y ? [] : [[Math.round(fx), Math.round(fy), 5, 2, T[4]], [Math.round(fx) + 1, Math.round(fy) + 1 - b, 4, 1, T[2]]]; })) };
  },
  own_glass(c) {
    // the night in the glass; in it somebody, as tall as he is, turned as he is, head and shoulders free in one pane
    const m = c.through, q = [m.x - m.w / 2 + 2, m.y - m.h / 2 + 2, m.x + m.w / 2 - 2, m.y + m.h / 2 - 2].map(Math.round), size = Math.round(Math.min(c.who.size * 0.96, m.h * 1.25)), near = Math.sign(c.who.x - m.x) || 1, two = m.w > 50, X = Math.round(two ? m.x + near * m.w * 0.22 : m.x), B = c.still(c.who.role, size).dots({ heading: c.who.dir > 0 ? SIDE : Math.PI }), y = Math.round(Math.max(q[3] + size * 0.22, q[1] + size * 1.12));
    const pic = (/** @type {number} */ k) => { const S = c.P(c.w, c.h), F = c.P(c.w, c.h), M = c.P(c.w, c.h); S.box('K', q[0], q[1], q[2] - q[0], q[3] - q[1]); if (k) S.poly('A', [q[0], q[1], q[0] + (q[2] - q[0]) * 0.4, q[1], q[0], q[1] + (q[3] - q[1]) * 0.6], null, 0);
      const rim = (/** @type {number} */ u, /** @type {number} */ v) => [[-1, 0], [1, 0], [0, -1]].some(([a, b]) => { const i = u + a, j = v + b; return i < 0 || i >= B.w || j < 0 || B.C[j * B.w + i] < 0; }); (k ? F : S).lay(B, X, y, (u, v, l) => (k ? dull(l, 0.85) : rim(u, v) ? 'C' : 'A'), q); const cx = Math.round((q[0] + q[2]) / 2); if (two) M.box('C', cx - 1, q[1], 2, q[3] - q[1]); M.box('C', q[0], q[1] + (q[3] - q[1]) * 0.72, q[2] - q[0], 2); return [{ p: S, z: m.z - 0.003 }, { p: F, z: m.z - 0.004, raw: true, mat: B.mat }, { p: M, z: m.z - 0.005 }]; };
    return { before: pic(0), steps: [pic(0), pic(1)] };
  },
  colleague(c) {
    // out of those who may be anywhere, the one whose coat is least like his
    const b = -c.who.dir, size = c.who.size, tone = (/** @type {string} */ r) => clothOf(c.still(r, Math.round(size)).dots({ heading: SIDE }), 0.26, 0.5), far = (/** @type {number} */ p, /** @type {number} */ q) => Math.abs((p >> 16) - (q >> 16)) + Math.abs(((p >> 8) & 255) - ((q >> 8) & 255)) + Math.abs((p & 255) - (q & 255)), own = tone(c.who.role)[1], role = ['doctor', 'miner', 'woman', 'oldMan', 'policeman'].filter((r) => r !== c.who.role).sort((p, q) => far(tone(q)[1], own) - far(tone(p)[1], own))[0], coat = tone(role), B = c.still(role, Math.round(size * 1.04)).dots({ heading: c.who.dir > 0 ? SIDE : Math.PI });
    const sx = c.who.x + b * 3, sy = c.who.y - size * 0.77, hand = (/** @type {number} */ up) => { const S = c.P(c.w, c.h), A = c.P(c.w, c.h), y = Math.round(sy - up), Q = (/** @type {number} */ u) => Math.round(sx + b * u); A.poly(dull(coat[0], 0.42), [Q(26), y + 1, Q(11), y - 4, Q(11), y + 4, Q(26), y + 12], null, 0).poly(dull(coat[1], 0.42), [Q(26), y + 1, Q(11), y - 4, Q(11), y - 1, Q(26), y + 5], null, 0).poly(dull(coat[2], 0.55), [Q(11), y - 4, Q(8), y - 4, Q(8), y + 4, Q(11), y + 4], null, 0); S.poly('3', [Q(8), y - 3, Q(1), y - 4, Q(1), y + 2, Q(8), y + 3], null, 0); for (let i = 0; i < 4; i++) S.box(i & 1 ? '3' : '4', b > 0 ? Q(1) - 4 : Q(1), y - 4 + i * 2, [4, 5, 5, 3][i], 1).box('1', b > 0 ? Q(1) - 4 : Q(1), y - 3 + i * 2, [4, 5, 5, 3][i], 1); S.box('5', Math.min(Q(7), Q(2)), y - 4, 5, 1); return [{ p: A, z: c.who.z - 0.008, raw: true, mat: B.mat }, { p: S, z: c.who.z - 0.01 }]; };
    const M = c.P(c.w, c.h), arm = c.P(c.w, c.h), x = Math.round(c.who.x + b * 34), cups = c.P(c.w, c.h), y = c.who.y - size * 0.55; M.lay(B, x, c.who.y, (_u, _v, q) => q);
    for (const [cx, cy, l] of [[x - b * 15, y - 3, 14], [x - b * 5, y + 4, 5]]) { arm.lock(coat[0], [cx + b * l, cy + 2, cx + b * 3, cy + 5], 5, 4, null, 0).lock(coat[1], [cx + b * l, cy + 1, cx + b * 3, cy + 4], 3, 2, null, 0); cups.box('3', cx - 1, cy + 2, 4, 3).box('E', cx - 3, cy - 1, 5, 6).box('C', c.lit > 0 ? cx - 3 : cx + 1, cy, 1, 5).box('A', cx - 2, cy - 1, 3, 1).box('D', cx - 1, cy - 4, 1, 2).box('D', cx, cy - 7, 1, 2); }
    return { steps: [hand(6), hand(0), [{ p: M, z: c.who.z + 0.004, raw: true, mat: B.mat }, { p: arm, z: c.who.z - 0.008, raw: true, mat: B.mat }, { p: cups, z: c.who.z - 0.01 }]] };
  },
};
/** an animal as it stands, its head turned to us. @param {any} S @param {any} q @param {any[]} T @param {number} lit */
function frontal(S, q, T, lit) {
  const B = q.B, d = q.dir, edge = (/** @type {number} */ u) => (d > 0 ? u >= B.w * 0.76 : u < B.w * 0.24), r = Math.max(2.4, B.h * 0.13), x = q.x + B.x + B.w * (d > 0 ? 0.8 : 0.2), y = q.y + B.y + Math.max(r * 1.4, B.h * 0.2);
  S.lay(B, q.x, q.y, (u, v, c) => (edge(u) && v < B.h * 0.62 ? -1 : c)); S.lock(T[1], [x - d * B.w * 0.16, q.y + B.y + B.h * 0.38, x, y + r * 0.4], Math.max(4, B.h * 0.3), Math.max(3, r * 1.1), null, 0);
  return facing(S, T, x, y, r, lit, q.kind);
}

// ---- what episode.js calls -------------------------------------------------------------------------------------------------------------
/** the letters of each, and what they are: the colours that have to be in the palette @type {Record<string, (T: any, c?: any) => Record<string, number>>} */
const STUFF = {
  quilt: (T) => ({ ...common(T), ...pick(stuff(T, '_abcd__', 0xe8e0cc, 0.8), 'abcd'), ...pick(stuff(T, '_mnop__', 0xb87868, 0.8), 'mnop'), ...pick(stuff(T, '____xyz', 0xf4e8d0), 'xyz') }),
  struck: (T) => ({ ...common(T), ...pick(stuff(T, '____xyz', 0xe0b47c), 'xyz') }),
  trunks: (T) => ({ ...common(T), ...pick(stuff(T, 'fghijkl', 0xb08a60), 'fghij') }),
  beast: (T, fur) => ({ ...common(T), ...pick(stuff(T, '_pqrst_', fur ?? 0xa08468, 1.55), 'pqrst') }),
};
const pick = (/** @type {Record<string, number>} */ P, /** @type {string} */ keys) => Object.fromEntries([...keys].map((k) => [k, P[k]]));
/** the letters that a drawing uses */
const USED = /** @type {Record<string, string>} */ ({ beds: 'KABCDE', quilt: 'KABabcdmnopyz134W', post: 'KABW0123456', windows: 'KB012345', trunks: 'KACghij', hair: 'KABCW0123456', backbend: 'KC0123456', glass_grown: 'KA134', beast: 'Kpqrst', same_one: 'K', stands_up: 'E', herd: 'ECDBK', coat_feet: 'KA2345', chair_taken: 'KABCD', all_doors: 'KBCDE0123', stern_down: 'KCDE', knock_inside: 'KCDE', struck: 'KCDExyz', dead_phone: 'KB56', steps_overhead: 'CDE', crow: 'KABCDE', own_glass: 'KAC', colleague: 'ABCDE1345' });
const palOf = (/** @type {string} */ kind, /** @type {any} */ light, /** @type {any} */ fur) => (STUFF[kind] ?? common)(roomTones(light), fur);
/** the colours of a scare under this light, for the palette @param {string} kind @param {{ shade: number[], lamp: number[], k?: number }} light @param {string} [animal] */
export const hitColors = (kind, light, animal) => { const P = palOf(kind, light, FUR[animal ?? '']); return [...new Set([...USED[kind].replace(/ /g, '')].map((k) => P[k]))]; };

/** the flat look: a colour as it is written, no lamp, no edge of light */
const INK = materialId({ receive: 0, lamps: 0, key: 0, rim: false, cast: false, shafts: false });
const SHADE = Object.freeze({ blend: 'alpha', lit: false, on: null, ramp: null, thin: 0, gain: 1, absorb: 1, onMat: false, air: false, parallax: null });
/**
 * @param {{ kind: string, side: number, view: number[], light: { shade: number[], lamp: number[], k?: number }, lit?: number, who?: { x: number, y: number, size: number, dir: number, role?: string, z?: number } | null, through?: any, marks?: any[], beasts?: any[], boat?: any, mate?: string | null, seed?: number, ground?: number, place?: string, outdoor?: boolean, skin?: number }} o
 *   side: the side of the picture it comes from, 1 right · lit: the side its lamp is on · view: px of the picture · all places in px of the picture (see Ctx)
 */
export function createHit(o) {
  const H = HITS[o.kind]; if (!H) throw new Error(`hit: no kind "${o.kind}" (have: ${Object.keys(HITS).join(' ')})`);
  const [w, h] = o.view, s = Math.sign(o.side) || 1, who = { z: Z.ACTOR, role: 'figure', ...(o.who ?? { x: w * (s > 0 ? 0.33 : 0.67), y: h * 0.8, size: 62, dir: -s }) }, marks = (o.marks ?? []).map((m) => ({ k: 1, z: 0.6, ...m })), T = roomTones(o.light), stills = new Map();
  /** @type {Ctx} */ const c = { kind: o.kind, s, lit: Math.sign(o.lit ?? 1) || 1, who, w, h, ground: o.ground ?? who.y, seed: o.seed ?? 1, z: 0.05, P: createPaper, X: (u) => Math.round(w * (s > 0 ? u : 1 - u)), T, through: o.through ? { k: 1, z: 0.6, ...o.through } : marks[0] ?? null, marks: marks.length ? marks : o.through ? [{ k: 1, z: 0.6, ...o.through }] : [], beasts: o.beasts ?? [], place: o.place ?? '', outdoor: Boolean(o.outdoor), boat: o.boat ?? null, mate: o.mate ?? (STAFF[o.place ?? ''] === (o.who?.role ?? '') ? 'man' : STAFF[o.place ?? '']) ?? 'guard', skin: o.skin ?? 0, still: (role, size) => { const k = `${role}${size}`; if (!stills.has(k)) stills.set(k, createStill({ role, size })); return stills.get(k); } };
  const fur = FUR[(c.beasts.find((b) => b.threat) ?? c.beasts[0])?.kind ?? ''], pal = palOf(o.kind, o.light, fur); c.G = pal; const D = DRAW[o.kind](c), ready = new Map(), rectsOf = (/** @type {Layer} */ l) => { if (!l.rects) { l.rects = ready.get(l.p) ?? l.p.rects(pal); ready.set(l.p, l.rects); } return l.rects; };
  const stepAt = (/** @type {number} */ f) => { let i = 0; while (i + 1 < H.at.length && f >= H.at[i + 1]) i++; return Math.min(i, D.steps.length - 1); }, layers = (/** @type {number} */ f) => (f < 0 ? (typeof D.before === 'function' ? D.before(f) : D.before ?? []) : D.steps[stepAt(f)]);
  return {
    /** which picture stands at this frame */ stepAt, layers, steps: D.steps, before: D.before, rectsOf,
    /** every colour it has, without those of somebody of the film */ colors: () => [...new Set([...D.steps.flat(), ...(typeof D.before === 'function' ? [-999, -36, -1].flatMap(D.before) : D.before ?? [])].filter((l) => !l.raw).flatMap((l) => rectsOf(l).map((q) => q[4])))],
    draw(/** @type {any} */ r, /** @type {number} */ x0, /** @type {number} */ y0, /** @type {number} */ f, /** @type {((n0: number, l: any) => void) | undefined} */ lamps) {
      for (const l of layers(f)) {
        if (l.a) { r.fx.style({ ...SHADE, z: l.z }); for (const [x, y, a, b, col] of rectsOf(l)) r.fx.rect(x0 + x, y0 + y, a, b, col, l.a); continue; }
        const n0 = r.batch.count, b = r.batch.style(l.raw ? { z: l.z, occ: 0, emis: 0, mat: l.mat ?? 0 } : { z: l.z, occ: 0, emis: 64, noGI: true, mat: INK }); for (const [x, y, a, e, col] of rectsOf(l)) b.rect(x0 + x, y0 + y, a, e, col);
        if (l.raw && lamps) { const q = rectsOf(l); if (q.length) lamps(n0, { z: l.z, at: [q.reduce((s2, v) => s2 + v[0], 0) / q.length, q.reduce((s2, v) => s2 + v[1], 0) / q.length] }); }
      }
      if (D.live) { const b = r.batch.style({ z: D.zl ?? 0.2, occ: 0, emis: 64, noGI: true, mat: INK }); for (const [x, y, a, e, col] of D.live(f)) b.rect(x0 + x, y0 + y, a, e, col); }
    },
  };
}
