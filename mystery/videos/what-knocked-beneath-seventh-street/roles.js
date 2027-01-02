// @ts-check
// Who is only in this film: the boy in the orange vest, the technician, the pale one from below.
import { ROLES, WARDROBE as W } from '../../pixelcore/sets/people.js';
import { LOOKS } from '../../pixelcore/sets/portraits/figure.js';

const R = /** @type {any} */ (ROLES), L = /** @type {any} */ (LOOKS);
const like = (/** @type {string} */ name, /** @type {any} */ colors, /** @type {any} */ look, /** @type {any} */ more = {}) => ({ ...R[name], row: { ...R[name].row, colors: { ...R[name].row.colors, ...colors } }, look: { ...(R[name].look ?? L[name]), ...look }, ...more });
const HAT = [0x38424e, 0x66727e, 0x98a4ae, 0xc6d0d6, 0xe8eef0], ORANGE = [0x3c180c, 0x702c10, 0xac4a18, 0xdc6c24, 0xf29a4c], WAX = [0x4a3f38, 0x7a6c5e, 0xa89a86, 0xcdbfa6, 0xe8dec6], SHIRT = [0x1c222a, 0x2e3742, 0x46525e, 0x66727c, 0x87929a];
R.apprentice ??= like('worker', { top: W.navy, over: ORANGE, skin: W.skin, hair: W.straw }, { face: 'soft', beard: undefined, build: 0.9, marks: [] }, { k: 0.95 }); // (no bands on the vest: the only pale thing at his shoulder is the hand)
R.cable_hand ??= like('engineer', { top: W.grey, legs: W.trousers, hair: W.straw }, { face: 'lean', hair: 'mop', beard: undefined, glass: 'round', build: 0.9 }, { k: 0.98, hold: undefined });
R.pale ??= like('patient', { skin: WAX, top: SHIRT, skirt: SHIRT, legs: WAX, shoes: WAX, hair: WAX }, { face: 'lean', hair: 'none', build: 0.7, hem: 0.3 }, { k: 1.16, idle: ['hang'] });
/** the lead with the helmet he was given for the way down: from the car to the last shaft */
R.caver ??= like('researcher', { hat: HAT }, { hat: 'hard', lamp: 1 });
R.archives_shirt ??= like('researcher', { top: W.cream, over: W.cream, legs: W.trousers }, { cut: 'jacket', hem: 0.45, collar: 'shirt', flare: 0, belt: 1 });
// who sleeps in the glass: the same bodies as everybody, washed out
R.sleeper ??= like('patient', { skin: WAX, top: SHIRT, skirt: SHIRT, legs: W.trousers, shoes: WAX, hair: W.grey }, { face: 'lean', hair: 'short', build: 0.85, hem: 0.3 }, { k: 1, idle: ['hang'], hold: undefined });
R.boy_asleep ??= like('apprentice', { skin: W.pale }, { hat: undefined, hair: 'mop' }, { k: 0.95, idle: ['hang'], hold: undefined });
// the crew at the shaft: masks on, and who signs the papers, without his oilskins
R.guard_mask ??= like('guard', { hat: W.olive, top: W.olive }, { hat: 'gasmask', hair: 'crop' });
R.boss_indoor ??= like('fisherman', { top: W.navy, over: W.navy, legs: W.trousers }, { hat: undefined, hair: 'crop', cut: 'jacket', hem: 0.42, collar: 'shirt', over: undefined, apron: undefined }, { hold: undefined });
