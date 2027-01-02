// @ts-check
// Who is only in this film: Ruth in her years, Lloyd, Ed, the men of the yard, the nine of the two boats, Dr. Marchetti, and June in hers.
import { ROLES, WARDROBE as W } from '../../pixelcore/sets/people.js';
import { LOOKS } from '../../pixelcore/sets/portraits/figure.js';
import { HAIR12 } from '../../pixelcore/sets/portraits/heads12.js';

const R = /** @type {any} */ (ROLES), L = /** @type {any} */ (LOOKS); void HAIR12;
const like = (/** @type {string} */ name, /** @type {any} */ colors, /** @type {any} */ look, /** @type {any} */ more = {}) => ({ ...R[name], gear: [], row: { ...R[name].row, colors: { ...R[name].row.colors, ...colors } }, look: { ...(R[name].look ?? L[name]), ...look }, ...more });
const KHAKI = [0x3a2d16, 0x655026, 0x927640, 0xbd9c5c, 0xdec083], DENIM = [0x16203a, 0x263a60, 0x3b598a, 0x5a7fb2, 0x86a8d2], STRIPE = [0x3a4a66, 0x667a9c, 0x97abc8, 0xc4d2e4, 0xeaf0f6], TEAL = [0x0c2a2e, 0x154a4c, 0x25706c, 0x3f988c, 0x70c0ae], WOOLRED = [0x3e0d12, 0x6e1a1e, 0x9c2e2a, 0xc44c3c, 0xe67c60], MUSTARD = [0x4a3008, 0x7c5412, 0xb07e20, 0xd8a63c, 0xf2cf74], FIELD = [0x1c2312, 0x36421f, 0x566532, 0x7c8c4c, 0xa6b474], MACK = [0x3c3626, 0x665d44, 0x948a6a, 0xbdb494, 0xddd6ba];
const ROSE = [0x4c1a24, 0x843646, 0xb85a68, 0xdc8a90, 0xf4bcb8], SHEET = [0x4a5660, 0x7a8890, 0xaab6ba, 0xd4dcda, 0xf4f6f0], NIGHTIE = [0x47536a, 0x7484a0, 0xa4b3c8, 0xd0dae6, 0xf2f6fa], GOOD = [0x141e3c, 0x223466, 0x365092, 0x5274ba, 0x80a0dc], FAWN = [0x4a3a22, 0x7a6238, 0xa88a54, 0xd0b27a, 0xecd6a6];

// the lead: hard hat with a lamp, two plaits, khaki, navy vest, tool belt
const RUTH = { face: 'soft', hair: 'plaits', hat: 'hard', lamp: 1, cut: 'jacket', hem: 0.45, collar: 'shirt', over: 'vest', belt: 1, marks: ['strap', 'pouch'], build: 0.94, boots: 0.13 };
const ruth = (/** @type {any} */ c, /** @type {any} */ l, /** @type {any} */ m = {}) => like('worker:1', { top: KHAKI, over: W.navy, legs: KHAKI, hair: W.chestnut, shoes: W.boot, ...c }, { ...RUTH, ...l }, { k: 0.96, idle: ['hips', 'hang', 'rest'], ...m });
R.ruth = ruth({}, {});
R.ruth_day = ruth({}, { lamp: 0 });
/** hat off: the canteen, the town hall, the trailer */
R.ruth_bare = ruth({}, { hat: undefined, lamp: 0 }, { hold: null });
R.ruth_night = like('woman', { top: NIGHTIE, skirt: NIGHTIE, legs: W.pale, hair: W.chestnut, shoes: W.cream }, { face: 'soft', hair: 'plaits', cut: 'dress', hem: 0.17, flare: 2, collar: 'round', build: 0.88 }, { hold: null, idle: ['hang', 'fold'] });
R.ruth_home = like('woman', { top: MUSTARD, skirt: MUSTARD, over: SHEET, legs: W.pale, hair: W.chestnut, shoes: W.brown }, { face: 'soft', hair: 'plaits', cut: 'dress', hem: 0.24, flare: 2, collar: 'white', over: 'apron', apron: 0.3, build: 0.9 }, { hold: null, idle: ['hang', 'hips'] });
R.ruth_coat = like('woman', { top: WOOLRED, legs: W.navy, hair: W.chestnut, shoes: W.boot }, { face: 'soft', hair: 'plaits', cut: 'coat', hem: 0.22, flare: 1, collar: 'high', belt: 1, build: 0.94, marks: ['scarf'] }, { hold: null, idle: ['hang', 'fold'] });
R.ruth_old = like('woman', { top: TEAL, legs: W.grey, hair: W.ash, shoes: W.brown }, { face: 'soft', hair: 'bun', glass: 'round', cut: 'jacket', hem: 0.34, collar: 'roll', build: 1, marks: ['buttons'] }, { hold: null, k: 0.93, idle: ['hang', 'hips'] });
R.ruth_oldcoat = like('woman', { top: WOOLRED, legs: W.grey, hair: W.ash, shoes: W.boot }, { face: 'soft', hair: 'bun', glass: 'round', cut: 'coat', hem: 0.24, collar: 'high', belt: 1, build: 1, marks: ['scarf'] }, { hold: null, k: 0.93 });

// Lloyd: a belly, a grey moustache, a yellow hard hat, a checked shirt under a vest
const LLOYD = { face: 'round', hair: 'ring', beard: 'moustache', hat: 'hard', lamp: 1, cut: 'jacket', hem: 0.42, collar: 'shirt', over: 'vest', belt: 1, marks: ['pouch'], build: 1.3 };
const lloyd = (/** @type {any} */ l, /** @type {any} */ m = {}) => like('worker', { top: WOOLRED, over: W.brown, legs: DENIM, hair: W.ash, shoes: W.boot, skin: W.skin }, { ...LLOYD, ...l }, { k: 1.0, pace: 0.9, idle: ['hips', 'hang', 'wipe'], ...m });
R.lloyd = lloyd({}); R.lloyd_bare = lloyd({ hat: undefined, lamp: 0 });
// Ed: long and thin, striped pajamas; in the day a cardigan
R.ed = like('man', { top: STRIPE, legs: STRIPE, hair: W.straw, shoes: WOOLRED, skin: W.pale }, { face: 'lean', hair: 'mop', beard: undefined, cut: 'jacket', hem: 0.4, collar: 'open', suit: 1, build: 0.84, marks: ['buttons'] }, { k: 1.04, hold: null, idle: ['hang', 'rest'] });
R.ed_day = like('man', { top: FIELD, legs: FAWN, hair: W.straw, shoes: W.brown, skin: W.pale }, { face: 'lean', hair: 'mop', beard: undefined, glass: 'half', cut: 'jacket', hem: 0.42, collar: 'shirt', build: 0.84, marks: ['buttons'] }, { k: 1.04, hold: null, idle: ['pockets', 'hang', 'rest'] });
R.ed_coat = like('man', { top: FAWN, legs: W.trousers, hair: W.straw, shoes: W.boot, skin: W.pale }, { face: 'lean', hair: 'crop', hat: 'flaps', beard: undefined, cut: 'coat', hem: 0.26, collar: 'high', build: 0.9, marks: ['scarf'] }, { k: 1.04, hold: null, idle: ['pockets', 'hang'] });
R.ed_old = like('man', { top: FAWN, legs: W.trousers, hair: W.ash, shoes: W.boot, skin: W.pale }, { face: 'lean', hair: 'crop', hat: 'flaps', beard: undefined, glass: 'half', cut: 'coat', hem: 0.26, collar: 'high', build: 0.92 }, { k: 1, pace: 0.8, hold: null });
// the yard
R.arne = like('man', { top: W.navy, legs: DENIM, hair: W.straw, over: TEAL, shoes: W.boot, skin: W.pale }, { face: 'child', hair: 'crop', hat: 'knit', beard: undefined, cut: 'jacket', hem: 0.42, collar: 'high', build: 0.88, marks: ['scarf'] }, { k: 0.97, hold: null, idle: ['hang', 'pockets'] });
R.bill = like('man', { top: W.brown, legs: W.trousers, hair: W.rust, shoes: W.boot, skin: [0x3e1410, 0x6e2a1e, 0xa64a34, 0xd0745a, 0xf0a486] }, { face: 'square', hair: 'crop', hat: 'brim', beard: 'moustache', cut: 'coat', hem: 0.34, collar: 'high', build: 1.3 }, { k: 1.07, hold: null, idle: ['hips', 'wipe'] });
R.pete = like('man', { top: W.olive, legs: DENIM, hair: W.black, shoes: W.boot, skin: W.tan }, { face: 'hook', hair: 'crop', hat: 'cap', beard: 'stubble', cut: 'jacket', hem: 0.42, collar: 'high', belt: 1, build: 1.02 }, { k: 1, hold: null, idle: ['hang', 'rest'] });
R.farmer_night = like('man', { top: SHEET, legs: DENIM, hair: W.ash, shoes: W.boot }, { face: 'hook', hair: 'ring', beard: undefined, cut: 'jacket', hem: 0.42, collar: 'open', over: 'bib', build: 1 }, { hold: null });
R.bakery = like('woman', { top: ROSE, skirt: ROSE, over: SHEET, legs: W.pale, hair: W.straw, shoes: W.brown }, { face: 'round', hair: 'bob', hat: 'kerchief', cut: 'dress', hem: 0.24, flare: 2, collar: 'white', over: 'apron', apron: 0.3, build: 0.94 }, { hold: null });
R.grayman = like('man', { top: W.grey, legs: W.grey, hair: W.black, shoes: W.black, skin: W.pale }, { face: 'square', hair: 'slick', beard: undefined, hat: undefined, cut: 'coat', hem: 0.22, collar: 'tie', build: 1 }, { k: 1.05, hold: null, idle: ['behind', 'hang'] });
R.tea_nurse = like('nurse', { hair: W.chestnut }, {}, { hold: null });
// the Foundation: a doctor as thin as her pencil
const ILSE = { face: 'hook', hair: 'bun', glass: 'half', hat: undefined, cut: 'coat', hem: 0.26, collar: 'shirt', build: 0.78, marks: ['badge'] };
R.ilse = like('scientist', { top: SHEET, over: SHEET, legs: W.navy, hair: W.black, skin: W.tan, shoes: W.black }, ILSE, { k: 0.93, hold: null, idle: ['fold', 'hang', 'think'] });
R.ilse_head = like('scientist', { top: MACK, legs: W.navy, hair: W.black, skin: W.tan, shoes: W.boot }, { ...ILSE, hat: 'headset', collar: 'high', belt: 1, marks: [] }, { k: 0.93, hold: null, idle: ['fold', 'hang'] });
const SOLDIER = { cut: 'jacket', hem: 0.42, collar: 'high', belt: 1, lamp: 1, boots: 0.15 };
const army = (/** @type {any} */ c, /** @type {any} */ l, /** @type {any} */ m = {}) => like('soldier', { top: FIELD, legs: FIELD, over: W.olive, ...c }, { ...SOLDIER, ...l }, { hold: null, idle: ['rest', 'hang'], ...m });
R.coyle = army({ hair: W.ash }, { face: 'square', hair: 'crop', hat: 'helmet', beard: 'moustache', marks: ['pouch', 'bands'], build: 1.24 }, { k: 1.07 });
R.coyle_bare = army({ hair: W.ash }, { face: 'square', hair: 'crop', hat: undefined, lamp: 0, beard: 'moustache', marks: ['pouch', 'bands'], build: 1.24 }, { k: 1.07 });
R.fry = army({ hair: W.rust, skin: W.pale }, { face: 'child', hair: 'crop', hat: 'helmet', marks: ['pack', 'strap'], build: 0.96 }, { k: 1.01 });
R.fry_bare = army({ hair: W.rust, skin: W.pale }, { face: 'child', hair: 'crop', hat: undefined, lamp: 0, marks: [], build: 0.96 }, { k: 1.01 });
R.private = army({ hair: W.black, skin: W.tan }, { face: 'round', hair: 'crop', hat: 'helmet', marks: ['pouch'], build: 1 }, { k: 0.99, hold: 'rifle' });
R.private_bare = army({ hair: W.black, skin: W.tan }, { face: 'round', hair: 'crop', hat: 'helmet', marks: ['pouch'], build: 1 }, { k: 0.99 });
R.soldier2 = army({ hair: W.chestnut, skin: W.umber }, { face: 'lean', hair: 'crop', hat: 'helmet', marks: ['pouch', 'pack'], build: 1.04 }, { k: 1.03 });
R.soldier3 = army({ hair: W.hair }, { face: 'hook', hair: 'crop', hat: 'helmet', marks: ['strap'], build: 1.02 }, { k: 0.98 });
R.soldier4 = army({ hair: W.black, skin: W.umber }, { face: 'square', hair: 'crop', hat: 'helmet', marks: ['pouch'], build: 1.1 }, { k: 1.04 });
R.marge = like('woman', { top: TEAL, skirt: TEAL, over: ROSE, legs: W.pale, hair: W.ash, shoes: WOOLRED }, { face: 'round', hair: 'bob', cut: 'dress', hem: 0.24, flare: 2, collar: 'white', over: 'apron', apron: 0.3, build: 1.16 }, { k: 0.92, hold: null });
// June. Her mother's two plaits, always something blue
const JUNE = { face: 'child', hair: 'plaits', hat: undefined, cut: 'dress', flare: 2, collar: 'white', marks: [] }, PINK = [0x54202a, 0x8c4444, 0xc27464, 0xe8a488, 0xfacdb0];
R.june4_bare = like('girl', { top: MACK, skirt: MACK, legs: PINK, skin: PINK, hair: W.chestnut, shoes: PINK }, { ...JUNE, hem: 0.2, collar: 'high', marks: ['shawl'], build: 0.9 }, { k: 0.6, hold: null });
R.june4 = like('girl', { top: DENIM, skirt: DENIM, legs: W.pale, hair: W.chestnut, skin: W.skin }, { ...JUNE, hem: 0.24, build: 0.86 }, { k: 0.6, hold: null, idle: ['behind', 'hang'] });
R.june10 = like('girl', { top: DENIM, skirt: DENIM, legs: W.pale, hair: W.chestnut, skin: W.skin }, { ...JUNE, hem: 0.3, build: 0.82 }, { k: 0.76, row: { ...R.girl.row, head: 0.22, colors: { ...R.girl.row.colors, top: DENIM, skirt: DENIM, legs: W.pale, hair: W.chestnut, skin: W.skin } }, hold: null, idle: ['hang', 'behind'] });
R.june18 = like('woman', { top: DENIM, skirt: DENIM, legs: W.pale, hair: W.chestnut, shoes: W.brown, skin: W.skin }, { face: 'soft', hair: 'long', cut: 'dress', hem: 0.24, flare: 2, collar: 'white', belt: 1, build: 0.86 }, { k: 1.0, hold: null, idle: ['hang', 'clasp'] });
R.june18_night = like('woman', { top: SHEET, skirt: SHEET, legs: W.pale, hair: W.chestnut, shoes: W.pale, skin: W.pale }, { face: 'soft', hair: 'long', cut: 'dress', hem: 0.16, flare: 2, collar: 'round', build: 0.84 }, { k: 1.0, hold: null });
R.june_coat = like('woman', { top: GOOD, legs: W.pale, hair: W.chestnut, shoes: W.pale, skin: W.skin }, { face: 'soft', hair: 'long', cut: 'coat', hem: 0.2, flare: 1, collar: 'high', belt: 1, build: 0.88 }, { k: 1.0, hold: null, idle: ['hang'] });
R.lockwoman = like('woman', { top: W.navy, legs: W.navy, hair: W.black, shoes: W.boot }, { face: 'lean', hair: 'bob', cut: 'jacket', hem: 0.4, collar: 'roll', build: 0.92 }, { hold: null });
R.riverman = like('guard', { top: W.navy, legs: W.navy }, { face: 'square', hat: 'peak', beard: 'stubble', build: 1.05 }, { hold: null });
export const NAMES = Object.keys(R);
