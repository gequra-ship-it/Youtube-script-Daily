// @ts-check
// Who is only in this film: Leonard (thin, old, wet), Gwyn of the buses, Colin, Mrs. Tate, Arthur of the lamps, Lyle with the cut rope, the two Beryls, Maureen, the lady of the exchange desk, and the gentlemen in tailcoats.
import { ROLES, WARDROBE as W } from '../../pixelcore/sets/people.js';
import { LOOKS } from '../../pixelcore/sets/portraits/figure.js';
import { FACE12 } from '../../pixelcore/sets/portraits/heads12.js';

// (the count book is black: people.js binds every book in rust[1], which is otherwise only the deep fold of a rust coat)
/** @type {any} */ (W).rust[1] = 0x14161d;
const R = /** @type {any} */ (ROLES), L = /** @type {any} */ (LOOKS), F = /** @type {any} */ (FACE12);
const like = (/** @type {string} */ name, /** @type {any} */ colors, /** @type {any} */ look, /** @type {any} */ more = {}) => ({ ...R[name], gear: [], row: { ...R[name].row, colors: { ...R[name].row.colors, ...colors } }, look: { ...(R[name].look ?? L[name]), ...look }, ...more });
/** a face that has been pressed: no fold, no shade, the eye kind and empty */
F.pressed ??= { s: F.soft.s.replace(/[dn]/g, 's'), f: F.soft.f.replace(/[dn]/g, 's'), q: F.soft.q.replace(/[dn]/g, 's') };
/** the same, when nobody may see it yet */
F.nothing ??= { s: F.soft.s.replace(/[dnso]/g, 'o'), f: F.soft.f.replace(/[dnso]/g, 'o'), q: F.soft.q.replace(/[dnso]/g, 'o') };
const COAT = [0x1e2128, 0x353a43, 0x535963, 0x777e88, 0x9fa6ae], HAT = [0x0c0e13, 0x191d25, 0x2b313c, 0x464f5e], WET = [0x1c232c, 0x2f3a46, 0x4b5b6a, 0x8fa6b6, 0xc2d4de], TAIL = [0x07080c, 0x10131a, 0x1b2029, 0x3a4352, 0x5a6578], WAX = [0x54443e, 0x9c8678, 0xd8c4b0, 0xf0e0cc, 0xfbf3e6];
const BUS = [0x0f1c34, 0x1b3157, 0x2c4d84, 0x4a72ae, 0x7c9fd0], STRIPE = [0x223a58, 0x3c628c, 0x6594bd, 0xa3c6dd, 0xdcebf2], PLUM = [0x24121f, 0x432238, 0x693a58, 0x925a7c, 0xb9849f], MOSS = [0x1e2010, 0x383c1c, 0x5b602e, 0x838846, 0xaab069], SAFE = [0x5a1e08, 0x97380e, 0xd05c1c, 0xee8a3c, 0xffb976];
const PINK = [0x4a1e2c, 0x7d3a4d, 0xb0627a, 0xd48fa2, 0xecb8c3], PEACH = [0x4c2a18, 0x85502f, 0xb97c50, 0xdba67a, 0xf0cba4], LINEN = [0x4a4c50, 0x7d8084, 0xb4b6b4, 0xdedcd2, 0xf6f2e6], HEATHER = [0x2a2440, 0x473e66, 0x6c6191, 0x978cb8, 0xc0b8d6], STEEL = [0x3c4148, 0x646b73, 0x9097a0, 0xb9bec3, 0xdfe1e0], RUSTY = [0x3a160c, 0x6a2d18, 0x9c4b2a, 0xc67448, 0xe5a47a];
const row = (/** @type {any} */ r, /** @type {any} */ c) => ({ ...r, row: { ...r.row, colors: { ...r.row.colors, ...c } } });

// Leonard: narrow, upright, a flat hat and a long grey overcoat, a moustache like a ruled line
const LEN = { face: 'hook', hair: 'crop', hat: 'flat', beard: 'moustache', cut: 'coat', hem: 0.27, collar: 'tie', build: 0.88 };
R.leonard ??= like('man', { top: COAT, legs: W.black, hair: W.ash, hat: HAT }, LEN, { idle: ['rest', 'think'] });
/** as he is in the store, hat off: shirt, braces, socks */
R.leonard_bed ??= like('man', { top: LINEN, legs: W.slate, hair: W.grey, shoes: W.cream }, { ...LEN, hat: undefined, hair: 'side', cut: 'jacket', hem: 0.48, collar: 'open', marks: ['braces'] }, { idle: ['hang', 'rest'] });
/** the coat, no hat: indoors, at the count */
R.leonard_bare ??= like('man', { top: COAT, legs: W.black, hair: W.ash }, { ...LEN, hat: undefined, hair: 'side' }, { idle: ['rest', 'think', 'hang'] });
/** two hundred and six days later: very thin, the hair hacked about, no hat */
R.leonard_thin ??= like('man', { top: COAT, legs: W.black, hair: W.ash, skin: W.pale }, { ...LEN, hat: undefined, hair: 'mop', beard: 'stubble', build: 0.72, collar: 'open' }, { idle: ['hang', 'rest'] });
/** the one who comes in: the same hat and coat, wet through */
R.leonard_wet ??= like('man', { top: WET, legs: W.black, hair: W.black, hat: HAT }, LEN, { idle: ['rest', 'hang'] });
/** the one on the telephone: slippers, dressing gown */
R.leonard_home ??= like('man', { top: RUSTY, legs: STRIPE, hair: W.ash, skin: W.pale, shoes: W.brown }, { ...LEN, hat: undefined, hair: 'mop', beard: 'stubble', build: 0.74, cut: 'coat', hem: 0.24, belt: 1, collar: 'high' }, { idle: ['hang', 'rest'] });
/** home again, in pyjamas: the hair is white now */
R.leonard_night ??= like('man', { top: STRIPE, legs: STRIPE, hair: W.ash, skin: W.pale, shoes: W.cream }, { ...LEN, hat: undefined, hair: 'side', cut: 'jacket', hem: 0.48, collar: 'open' }, { idle: ['hang', 'rest'] });
/** seventy-five */
R.leonard_old ??= like('man', { top: MOSS, legs: W.grey, hair: W.white, skin: W.pale, shoes: W.brown }, { face: 'hook', hair: 'ring', hat: undefined, beard: 'moustache', glass: 'round', cut: 'jacket', hem: 0.43, collar: 'tie', build: 0.82 }, { k: 0.97, idle: ['rest', 'hang'], pace: 0.8 });
R.gwyn ??= like('man', { top: BUS, legs: BUS, hair: W.hair, skin: W.skin }, { face: 'round', hair: 'crop', hat: undefined, beard: 'short', cut: 'jacket', hem: 0.4, collar: 'tie', build: 1.34, marks: ['buttons'] }, { k: 1.1, idle: ['pockets', 'hips', 'rest'] });
R.gwyn_vest ??= like('man', { top: W.white, legs: BUS, hair: W.hair }, { face: 'round', hair: 'crop', hat: undefined, beard: 'short', cut: 'jacket', hem: 0.47, sleeve: 0.1, collar: 'open', build: 1.34 }, { k: 1.1, idle: ['hang', 'hips'] });
R.gwyn_coat ??= like('man', { top: BUS, legs: BUS, hair: W.hair, hat: BUS }, { face: 'round', hair: 'crop', hat: 'peak', beard: 'short', cut: 'coat', hem: 0.26, collar: 'high', build: 1.34, marks: ['buttons'] }, { k: 1.1, idle: ['hang', 'rest'] });
R.gwyn_pressed ??= like('man', { top: TAIL, legs: TAIL, hair: W.hair, skin: WAX }, { face: 'pressed', hair: 'slick', hat: undefined, beard: 'short', cut: 'coat', hem: 0.24, collar: 'tie', build: 1.34, flare: 0 }, { k: 1.12, idle: ['clasp', 'rest'] });
R.colin ??= like('child', { top: STRIPE, legs: STRIPE, hair: W.straw, shoes: W.skin }, { face: 'child', hair: 'mop', cut: 'jacket', hem: 0.4, collar: 'round', build: 0.95, marks: ['buttons'] }, { k: 0.72, idle: ['hang', 'rest'] });
R.colin_day ??= like('child', { top: SAFE, legs: W.navy, hair: W.straw }, { face: 'child', hair: 'mop', cut: 'jacket', hem: 0.45, collar: 'roll', build: 0.95, marks: [] }, { k: 0.72, idle: ['hang', 'pockets'] });
R.tate ??= like('woman', { top: PLUM, skirt: PLUM, legs: W.black, hair: W.white, skin: W.pale }, { face: 'hook', hair: 'bun', glass: undefined, cut: 'dress', hem: 0.16, flare: 1, collar: 'white', belt: 1, build: 0.9, marks: [] }, { k: 1, idle: ['clasp', 'rest'] });
R.tate_night ??= like('woman', { top: LINEN, skirt: LINEN, legs: LINEN, hair: W.white, skin: W.pale }, { face: 'hook', hair: 'bun', cut: 'robe', hem: 0.07, flare: 2, collar: 'white', build: 0.9 }, { k: 1, idle: ['clasp', 'rest'] });
/** the old man of the lamps. He has been Leonard for thirty-one years longer */
R.arthur ??= like('oldMan', { top: W.brown, over: W.straw, legs: MOSS, hair: W.white, hat: W.brown, skin: W.tan }, { face: 'hook', hair: 'ring', hat: 'cloth', beard: 'full', glass: undefined, cut: 'jacket', hem: 0.4, collar: 'shirt', over: 'vest', marks: ['scarf'], build: 0.9 }, { k: 0.97, idle: ['rest', 'hang'], pace: 0.85 });
R.arthur_bare ??= { ...R.arthur, look: { ...R.arthur.look, hat: undefined } };
R.lyle ??= like('man', { top: SAFE, over: W.navy, legs: W.navy, hair: W.chestnut, hat: W.white, skin: W.skin }, { face: 'lean', hair: 'crop', hat: 'hard', lamp: 1, beard: undefined, cut: 'jacket', hem: 0.45, collar: 'high', over: undefined, belt: 1, marks: ['strap', 'pouch'], boots: 0.13, build: 1 }, { k: 1, idle: ['hips', 'rest'] });
R.lyle_young ??= like('man', { top: W.navy, legs: W.grey, hair: W.chestnut }, { face: 'lean', hair: 'side', hat: undefined, beard: undefined, cut: 'jacket', hem: 0.44, collar: 'tie', build: 0.94 }, { k: 1, idle: ['rest', 'think'] });
R.beryl ??= like('woman', { top: PINK, skirt: PINK, legs: W.skin, hair: W.rust }, { face: 'soft', hair: 'bob', cut: 'dress', hem: 0.24, flare: 2, collar: 'white', belt: 1, build: 0.86, sleeve: 0.5 }, { k: 0.95, idle: ['hips', 'rest', 'hang'] });
/** the same face, twenty years of other dinners */
R.beryl_two ??= like('woman', { top: HEATHER, skirt: HEATHER, legs: W.skin, hair: W.ash }, { face: 'round', hair: 'bob', glass: 'round', cut: 'dress', hem: 0.2, flare: 2, collar: 'round', belt: 0, build: 1.14, marks: ['shawl'] }, { k: 0.95, idle: ['clasp', 'rest'] });
R.maureen ??= like('woman', { top: PEACH, skirt: PEACH, over: LINEN, legs: W.skin, hair: W.chestnut }, { face: 'soft', hair: 'bun', cut: 'dress', hem: 0.24, flare: 2, collar: 'round', belt: 1, over: 'apron', apron: 0.24, build: 0.96, sleeve: 0.5 }, { k: 0.95, idle: ['rest', 'hang'] });
R.maureen_old ??= like('woman', { top: PEACH, skirt: PEACH, legs: W.grey, hair: W.white, skin: W.pale }, { face: 'soft', hair: 'bun', glass: 'round', cut: 'dress', hem: 0.17, flare: 1, collar: 'round', build: 1, marks: ['shawl'] }, { k: 0.92, idle: ['rest', 'clasp'] });
/** the only one in the place who shows her face, and all her own wrinkles */
R.clerk ??= like('woman', { top: RUSTY, skirt: W.navy, legs: W.black, hair: W.ash, skin: W.skin }, { face: 'hook', hair: 'bun', glass: 'round', cut: 'jacket', hem: 0.42, collar: 'white', belt: 0, build: 0.94 }, { k: 0.96, idle: ['clasp', 'rest'] });
// the gentlemen of the house: black tailcoat, white collar, a very good haircut
const STAFF = { face: 'pressed', hair: 'slick', hat: undefined, beard: undefined, cut: 'coat', hem: 0.22, collar: 'tie', build: 0.94, flare: 0 };
R.assistant ??= like('man', { top: TAIL, legs: TAIL, shoes: W.black, hair: W.black, skin: WAX }, STAFF, { k: 1.14, idle: ['clasp', 'rest', 'behind'] });
R.assistant_two ??= like('man', { top: TAIL, legs: TAIL, shoes: W.black, hair: W.ash, skin: WAX }, { ...STAFF, hair: 'side', build: 1.04 }, { k: 1.06, idle: ['clasp', 'rest', 'behind'] });
R.assistant_dark ??= { ...R.assistant, look: { ...R.assistant.look, face: 'nothing' }, eyes: false };
R.assistant_two_dark ??= { ...R.assistant_two, look: { ...R.assistant_two.look, face: 'nothing' }, eyes: false };
R.lunt ??= like('man', { top: TAIL, legs: TAIL, hair: W.chestnut, skin: WAX }, { ...STAFF, hair: 'crop', build: 1.08 }, { k: 1.08, idle: ['clasp', 'rest'] });
// who lives behind the carpets
R.sleeper_m ??= like('man', { top: W.scrub, legs: STRIPE, hair: W.chestnut }, { hair: 'crop', beard: 'stubble', cut: 'jacket', collar: 'open' }, { idle: ['rest', 'hang'] });
R.sister_a ??= like('woman', { top: W.scrub, skirt: W.scrub, hair: W.hair }, { face: 'soft', hair: 'bob', cut: 'dress', hem: 0.2, flare: 2, collar: 'white', build: 0.84 }, { k: 0.94, idle: ['rest', 'fold'] });
R.sister_b ??= row(R.sister_a, { top: W.olive, skirt: W.olive });
R.small_girl ??= like('girl', { top: LINEN, skirt: LINEN, hair: W.hair }, { face: 'child', hair: 'plaits', cut: 'dress', hem: 0.12, flare: 1, collar: 'white', build: 0.85 }, { k: 0.6, idle: ['hang'] });
R.pollster ??= like('woman', { top: RUSTY, skirt: RUSTY, legs: W.black, hair: W.straw }, { face: 'soft', hair: 'bob', cut: 'coat', hem: 0.24, collar: 'high', belt: 1, build: 0.86 }, { k: 0.96, hold: 'clipboard', idle: ['rest'] });
export const CLOTHES = { COAT, HAT, WET, TAIL, WAX, BUS, STRIPE, PLUM, LINEN, PINK, PEACH, HEATHER, RUSTY, SAFE };
R.priest ??= like('man', { top: W.black, legs: W.black, hair: W.grey, skin: W.skin }, { face: 'long' in F ? 'long' : 'lean', hair: 'ring', glass: 'round', cut: 'coat', hem: 0.12, collar: 'roll', build: 0.92 }, { k: 1, idle: ['clasp', 'rest'] });
R.mother ??= like('woman', { top: W.olive, skirt: W.olive, legs: W.skin, hair: W.hair }, { face: 'soft', hair: 'bun', cut: 'dress', hem: 0.2, flare: 2, collar: 'round', belt: 1, build: 0.9, marks: ['shawl'] }, { k: 0.94, idle: ['rest', 'clasp'] });
R.lunt_back ??= { ...R.lunt };
