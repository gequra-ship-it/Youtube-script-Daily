// @ts-check
// Who is only in this film: the archivist in shirt and waistcoat, Dennis, Dr. Selwyn, Graham, Lionel, the night nurse without a face, the people of the old ward.
import { ROLES, WARDROBE as W } from '../../pixelcore/sets/people.js';
import { LOOKS } from '../../pixelcore/sets/portraits/figure.js';
import { FACE12, GLASS12, HAT12, WIDE12 } from '../../pixelcore/sets/portraits/heads12.js';

const R = /** @type {any} */ (ROLES), L = /** @type {any} */ (LOOKS), F = /** @type {any} */ (FACE12), G = /** @type {any} */ (GLASS12), H = /** @type {any} */ (HAT12);
const like = (/** @type {string} */ name, /** @type {any} */ colors, /** @type {any} */ look, /** @type {any} */ more = {}) => ({ ...R[name], gear: [], row: { ...R[name].row, colors: { ...R[name].row.colors, ...colors } }, look: { ...(R[name].look ?? L[name]), ...look }, ...more });
/** a head on which the eye finds nothing to hold on to */
F.blank ??= Object.fromEntries(['s', 'f', 'q'].map((v) => [v, F.soft[v].replace(/[on]/g, 's')]));
/** the same, pulled sideways: what is left of Graham when nobody can look at him */
F.smear ??= { s: '............./...dddddd..../.ddddddddssss/..dddddddss../ddddddddsss../..ddddddsssss/..dddddddss../.ddddddddsssss/..dddddddss../...ddddsssss./....ddddss.../......ddd....', f: '............./...ddddsss.../ddddddssssssss/..dddddssss../..ddddddsssss/.ddddddsssss./..dddddssss../dddddddssss../..ddddsssssss/...dddssss.../...dddssss.../....ddss.....', q: F.soft.q.replace(/[on]/g, 's') };
const BONE = [0x3c4a44, 0x66786e, 0x93a598, 0xbccabb, 0xdde6d8], LINEN = [0x3e4a4c, 0x6c7b7c, 0x9fadaa, 0xced8d0, 0xf0f3ea], NURSE = [0x17282a, 0x27413f, 0x3f625c, 0x5f877d, 0x8db3a4], GOWN = [0x2c3a36, 0x4a5f57, 0x748b7f, 0xa0b5a6, 0xc8d8c9];
const SHIRT = [0x3f424a, 0x6b707a, 0x9a9fa6, 0xc4c8c8, 0xe6e6de], VEST = [0x1c1310, 0x35241b, 0x553a2a, 0x775440, 0x9a7558], COVER = [0x101a34, 0x1b2c54, 0x2a447c, 0x4163a2, 0x6b8bc2], MOSS = [0x1a1e10, 0x30381c, 0x4d5a2c, 0x6f7f42, 0x95a564], ROBE = [0x3a1a2a, 0x602c44, 0x8c4562, 0xb56684, 0xd493a8];

// the lead: shirt sleeves, brown waistcoat, white cotton gloves, round glasses
const LEAD = { gloves: 'wW', face: 'lean', hair: 'side', glass: 'round', cut: 'jacket', hem: 0.47, collar: 'shirt', over: 'vest', marks: [], build: 0.9 };
R.archivist = like('archivist', { top: SHIRT, over: VEST, legs: W.grey, hair: W.chestnut, shoes: W.boot }, LEAD, { hold: null, idle: ['rest', 'think', 'hang'] });
/** in his own socks, on the ward */
R.archivist_socks ??= { ...R.archivist, row: { ...R.archivist.row, colors: { ...R.archivist.row.colors, shoes: W.cream } } };
/** the coat he puts on to leave */
R.archivist_coat ??= like('archivist', { top: W.brown, over: W.brown, legs: W.grey, hair: W.chestnut }, { ...LEAD, gloves: undefined, cut: 'coat', hem: 0.26, flare: 1, collar: 'high', over: undefined, belt: 1 }, { hold: null, idle: ['pockets', 'rest'] });
R.dennis ??= like('man', { top: MOSS, legs: W.trousers, hair: W.ash, skin: W.skin }, { face: 'round', hair: 'ring', beard: 'moustache', cut: 'jacket', hem: 0.42, collar: 'shirt', build: 1.18, marks: ['buttons'] }, { k: 0.98, idle: ['rest', 'hang'] });
R.selwyn ??= like('man', { top: W.grey, legs: W.grey, hair: W.ash, skin: W.pale, shoes: W.black }, { face: 'hook', hair: 'side', beard: undefined, glass: 'round', cut: 'jacket', hem: 0.42, collar: 'tie', build: 0.84 }, { k: 1.02, idle: ['behind', 'clasp', 'rest'] });
/** after the tie, the belt, the shoes and the glasses */
R.selwyn_bare ??= like('man', { top: LINEN, legs: W.grey, hair: W.ash, skin: W.pale, shoes: W.cream }, { face: 'hook', hair: 'side', beard: undefined, glass: undefined, cut: 'jacket', hem: 0.5, collar: 'open', build: 0.8 }, { k: 1.02, idle: ['hips', 'hang'] });
R.selwyn_tieless ??= like('man', { top: LINEN, legs: W.grey, hair: W.ash, skin: W.pale, shoes: W.cream }, { face: 'hook', hair: 'side', beard: undefined, glass: 'round', cut: 'jacket', hem: 0.5, collar: 'open', build: 0.8 }, { k: 1.02, idle: ['hips', 'hang'] });
R.graham ??= like('man', { top: W.grey, legs: W.navy, hair: W.hair, skin: W.skin }, { face: 'soft', hair: 'mop', beard: undefined, cut: 'jacket', hem: 0.47, collar: 'shirt', build: 0.96 }, { k: 1.02, idle: ['hang', 'pockets'] });
R.graham_gone ??= like('man', { top: W.grey, legs: W.navy, hair: W.grey, skin: W.grey }, { face: 'smear', hair: 'mop', beard: undefined, cut: 'jacket', hem: 0.47, collar: 'shirt', build: 0.96 }, { k: 1.02, eyes: false });
R.lionel ??= like('man', { top: COVER, legs: COVER, hair: W.ash, skin: W.umber }, { face: 'lean', hair: 'crop', beard: 'short', hat: undefined, cut: 'jacket', hem: 0.47, suit: 1, collar: 'high', belt: 1, build: 1 }, { k: 0.97, idle: ['hang', 'rest'] });
R.lou ??= like('guard', {}, { face: 'round', build: 1.16 }, { k: 1.02 });
R.sister ??= like('woman', { top: ROBE, legs: W.pale, hair: W.ash, shoes: W.cream }, { face: 'soft', hair: 'bob', cut: 'coat', hem: 0.16, flare: 1, collar: 'high', belt: 1, build: 0.88 }, { k: 0.95, idle: ['hang', 'rest'] });
R.sister_out ??= like('woman', { top: W.rust, legs: W.navy, hair: W.ash }, { face: 'soft', hair: 'bob', cut: 'jacket', hem: 0.42, collar: 'roll', build: 0.88 }, { k: 0.95, idle: ['hang', 'rest'] });
// the ward. The nurse: a head taller than anybody, a long apron, a cap like a folded sail
H.sail ??= { up: 7, wide: 3, s: '......www........../.....wwwww........./....wwwwwwww......./...wwwwwwwwwww...../..WwwwwwwwwwwwwWW../.WWwwwwwwwwwwwW..../WWWWwwwwwwwwWW...../.WW.WWWWWWWW......./....WW............./..................', f: '......wwwwwww....../....wwwwwwwwwww..../..wwwwwwwwwwwwwww../.WwwwwwwwwwwwwwwwW./WWwwwwwwwwwwwwwwwWW/.WWwwwwwwwwwwwwwWW./...WWWWWWWWWWWWW.../....WW.......WW..../.................../...................', b: '......wwwwwww....../....wwwwwwwwwww..../..wwwwwwwwwwwwwww../.WwwwwwwwwwwwwwwwW./WWwwwwwwwwwwwwwwwWW/.WWwwwwwwwwwwwwwWW./...WWWWWWWWWWWWW.../....WWWWWWWWWWW..../.....WWWWWWWWW...../...................' };
G.crooked ??= { s: '............./............./............./............./.......HHHH../.......H..H../......HHHH.../..HHHH......./............./............./............./.............', f: '............./............./............./......HHHHH../......H...H../.HHHHHH...H../.H...HHHHHH../.H...H......./.HHHHH......./............./............./.............' };
const NIGHT = { face: 'blank', hair: 'bun', hat: 'sail', cut: 'dress', hem: 0.1, flare: 2, sleeve: 1, collar: 'white', belt: 1, over: 'apron', apron: 0.13, build: 0.82 };
R.night_nurse ??= like('nurse', { skin: BONE, top: NURSE, skirt: NURSE, over: LINEN, legs: LINEN, shoes: W.white, hair: W.black }, NIGHT, { k: 1.14, eyes: false, pace: 0.8, idle: ['clasp', 'rest'] });
R.night_nurse_glasses ??= { ...R.night_nurse, look: { ...R.night_nurse.look, glass: 'crooked' } };
R.sick ??= like('patient', { skin: BONE, top: GOWN, skirt: GOWN, legs: BONE, shoes: BONE, hair: W.ash }, { face: 'hook', hair: 'ring', hat: undefined }, { k: 0.95, idle: ['hang'] });
R.sick_woman ??= like('patient', { skin: BONE, top: GOWN, skirt: GOWN, legs: BONE, shoes: BONE, hair: W.ash }, { face: 'soft', hair: 'long' }, { k: 0.92, idle: ['hang'] });
/** three more of the ward, so that no two neighbours are the same */
R.sick_girl ??= like('patient', { skin: BONE, top: GOWN, skirt: GOWN, legs: BONE, shoes: BONE, hair: W.chestnut }, { face: 'child', hair: 'plaits' }, { k: 0.78, idle: ['hang'] });
R.sick_beard ??= like('patient', { skin: BONE, top: LINEN, skirt: LINEN, legs: BONE, shoes: BONE, hair: W.brown }, { face: 'round', hair: 'crop', beard: 'short', hat: undefined }, { k: 1, idle: ['hang'] });
R.sick_bun ??= like('patient', { skin: BONE, top: W.rust, skirt: GOWN, legs: BONE, shoes: BONE, hair: W.ash }, { face: 'soft', hair: 'bun' }, { k: 0.9, idle: ['hang'] });
R.sick_boy ??= like('patient', { skin: BONE, top: GOWN, skirt: GOWN, legs: BONE, shoes: BONE, hair: W.hair }, { face: 'child', hair: 'mop' }, { k: 0.72, idle: ['hang'] });
void WIDE12;
/** the third man: dark glasses, looking at his own shoes */
R.third_man ??= like('man', { top: W.navy, legs: W.navy, hair: W.hair }, { face: 'square', hair: 'crop', beard: undefined, glass: 'dark', cut: 'jacket', hem: 0.47, suit: 1, collar: 'high' }, { k: 1, bow: 0.12 });
R.wife ??= like('woman', { top: LINEN, hair: W.ash, skin: W.umber }, { face: 'soft', hair: 'long', cut: 'dress', collar: 'round' }, { k: 0.95, idle: ['hang'] });
/** Graham's wife: brown hair, a dark red coat */
R.graham_wife ??= like('woman', { top: W.rust, legs: W.navy, hair: W.chestnut }, { face: 'soft', hair: 'long', cut: 'coat', hem: 0.24, flare: 1, collar: 'high', belt: 1, build: 0.88 }, { k: 0.95, idle: ['hang'] });
/** the wife at the gate: headscarf, long skirt */
R.gate_wife ??= like('woman', { top: W.navy, skirt: W.brown, legs: W.brown, hair: W.ash }, { face: 'soft', hair: 'bun', hat: 'kerchief', cut: 'dress', hem: 0.16, flare: 2, collar: 'high', build: 0.94 }, { k: 0.94, idle: ['hang'] });
/** the sister as he knew her, before the gray */
R.sister_young ??= like('woman', { top: W.cream, skirt: W.rust, legs: W.pale, hair: W.chestnut }, { face: 'soft', hair: 'bob', cut: 'dress', hem: 0.24, flare: 2, collar: 'round', belt: 1, build: 0.84 }, { k: 0.93, idle: ['hang', 'rest'] });
/** the woman from payroll: bun, blue cardigan, skirt */
R.payroll ??= like('woman', { top: COVER, skirt: W.grey, legs: W.pale, hair: W.hair }, { face: 'round', hair: 'bun', cut: 'dress', hem: 0.24, flare: 1, collar: 'round', belt: 1, build: 1.02 }, { k: 0.95, idle: ['hang'] });
/** a boy as somebody remembers him at the wrong moment: all of one pale colour */
const PALE = [0x6d7f8c, 0x8ba0ab, 0xa9bcc4, 0xc4d3d8, 0xdbe6e8];
R.pale_boy ??= { ...like('child', { skin: PALE, top: PALE, legs: PALE, skirt: PALE, shoes: PALE, hair: PALE }, {}, {}), eyes: false };
