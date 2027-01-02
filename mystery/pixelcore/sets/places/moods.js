// @ts-check
// The colour moods of a place by name. One mood is one hue family for the walls and the dark, one accent, a colour for the main light and the kinds of main
// light it likes. Two lights stand against each other in every one: lamps and fires warm, the night, the day or the open door cool (sepia and clinic the other way
// round), and the dark leans to the cool one (`shade`), so that a picture is never one tone. A film names its moods, so that two films after each other do not look alike: biome: { kind, mood: 'rust' } and grade: MOODS.rust.grade.
//   without a name: the mood of the grade of the chapter (moodOf); places list four moods that suit them (PLACE_MOODS), the first is theirs by nature
//   filmMoods(n): the moods of film number n; film n and film n + 1 share none
// Pure data and pure functions. Table with pictures: qa/SCENE3D.md, "MOODS".

/**
 * grade: of palette.js, gives the dark its hue · time: what the windows show when the place is not told · hue: [degrees in OKLab, how much] · pull: how far
 * stuffs go over · accent: hues that keep their colour · light: of the main light · low: of table lamps and of rooms behind doors · sky: of sun, moon or street
 * through windows · door, roof: of an open door and a skylight, if not the sky's · main: kinds of main light, the place takes what it has (lamp blinds window street door low skylight torch) · shade: the
 * light from everywhere, linear: brightness and hue of the dark · open: the same under the open sky at night · fill, k: the dark, the light
 * @typedef {{ grade: string, time: string, hue?: [number, number], pull?: number, accent?: number[], light?: number, low?: number, sky?: number, skyK?: number, main: string[], fill?: number, k?: number, door?: number, roof?: number, shade?: number[], open?: number[], about: string }} Mood
 */
/** @type {Readonly<Record<string, Mood>>} */
export const MOODS = Object.freeze({
  navy:   { grade: 'night', time: 'night', main: ['lamp'], open: [0.27, 0.335, 0.46], about: 'navy dark, amber or cold lamps (each layout its own)' },
  bottle: { grade: 'e1960s', time: 'night', hue: [172, 0.04], pull: 0.66, accent: [85, 40], light: 0xffb06a, low: 0xffa85c, sky: 0x9cc8f4, skyK: 3, main: ['lamp', 'blinds', 'skylight'], fill: 0.92, k: 1.35, shade: [0.058, 0.09, 0.102], open: [0.33, 0.43, 0.5], about: 'bottle green, amber lamps against a blue night' },
  rust:   { grade: 'forge', time: 'night', hue: [45, 0.055], pull: 0.78, accent: [235], light: 0xffb468, low: 0xffa860, sky: 0xa9cdf0, skyK: 4.4, main: ['door', 'street', 'skylight'], fill: 1.1, k: 1.6, shade: [0.09, 0.098, 0.136], open: [0.24, 0.25, 0.34], about: 'rust and brown under pale blue light, amber lamps' },
  violet: { grade: 'void', time: 'dusk', hue: [302, 0.055], pull: 0.84, accent: [10], light: 0xffb08c, low: 0xffb088, sky: 0xa4b4ff, skyK: 3.5, main: ['low', 'street', 'skylight'], fill: 0.8, k: 1.3, shade: [0.066, 0.058, 0.1], open: [0.3, 0.285, 0.44], about: 'violet dusk, rose lamps against the blue hour' },
  rain:   { grade: 'overcast', time: 'day', hue: [85, 0.006], pull: 0.92, accent: [26, 60], light: 0xffc078, low: 0xffb870, sky: 0xe6f0fa, skyK: 4.6, main: ['window', 'skylight'], fill: 0.36, open: [0.14, 0.155, 0.18], about: 'grey day of rain, one red thing, a warm lamp' },
  sepia:  { grade: 'sepia', time: 'day', hue: [72, 0.05], pull: 0.84, accent: [195], light: 0x86d0ee, low: 0xf0c880, sky: 0xffe2a8, skyK: 3.6, shade: [0.082, 0.09, 0.118], main: ['blinds', 'window', 'lamp'], fill: 0.62, open: [0.17, 0.175, 0.21], about: 'sepia in late sun, pale blue lamps and shadows' },
  clinic: { grade: 'clinical', time: 'night', hue: [190, 0.02], pull: 0.86, accent: [26, 60], light: 0xf2fff8, low: 0xffc07c, sky: 0xffcc8c, skyK: 3.2, main: ['lamp', 'skylight'], roof: 0xf2fff8, fill: 0.72, k: 1.5, open: [0.16, 0.21, 0.24], about: 'pale mint and white, one red thing, a warm lamp' },
  ember:  { grade: 'crimson', time: 'night', hue: [18, 0.05], pull: 0.82, accent: [60], light: 0xff9058, low: 0xffaa58, sky: 0x8caef0, door: 0xff9058, skyK: 3.2, main: ['low', 'door', 'street'], fill: 1.05, k: 1.5, shade: [0.1, 0.072, 0.118], open: [0.25, 0.22, 0.34], about: 'black red and fire, a blue night outside' },
  ochre:  { grade: 'e1960s', time: 'night', hue: [100, 0.045], pull: 0.74, accent: [235], light: 0xffcc5c, low: 0xffc458, sky: 0x94c0f4, skyK: 3.4, main: ['torch', 'lamp', 'street'], fill: 0.9, k: 1.45, shade: [0.07, 0.08, 0.1], open: [0.34, 0.385, 0.48], about: 'olive and sodium yellow against a blue night' },
});
export const MOOD_NAMES = Object.freeze(Object.keys(MOODS));

/** grades that are not the grade of a mood → the mood they are nearest to */
const NEAR = /** @type {Record<string, string>} */ ({ moonlit: 'navy', storm: 'navy', blackout: 'navy', polar_night: 'navy', dusk: 'violet', archive: 'navy', modern: 'navy', e1930s: 'navy', noon: 'rain', blizzard: 'rain', dawn: 'violet', deepsea: 'bottle', fluorescent: 'clinic', candle: 'ember', e1890s: 'sepia', e1980s: 'ochre', sandstorm: 'ochre' });

/** four moods that suit a place; any other name may be used as well */
export const PLACE_MOODS = /** @type {Readonly<Record<string, string[]>>} */ (Object.freeze({
  ward: ['clinic', 'rain', 'bottle', 'violet'], operating_room: ['clinic', 'bottle', 'ember', 'navy'], lab: ['bottle', 'clinic', 'violet', 'navy'], office: ['rust', 'bottle', 'rain', 'ochre'], archive: ['sepia', 'bottle', 'rust', 'navy'],
  corridor: ['bottle', 'ember', 'rain', 'navy'], cell_block: ['rust', 'ochre', 'rain', 'navy'], cafeteria: ['clinic', 'rust', 'rain', 'ochre'], control_room: ['bottle', 'ember', 'navy', 'sepia'], interview_room: ['ochre', 'rust', 'navy', 'clinic'], morgue: ['clinic', 'violet', 'bottle', 'navy'],
  home_kitchen: ['rust', 'bottle', 'rain', 'navy'], living_room: ['ember', 'violet', 'rain', 'sepia'], bedroom: ['violet', 'navy', 'rust', 'rain'], inn: ['sepia', 'ember', 'violet', 'navy'], shop_store: ['ochre', 'bottle', 'rain', 'navy'], department_store: ['violet', 'sepia', 'rain', 'navy'],
  church_convent: ['ember', 'navy', 'rain', 'sepia'], bakery_kitchen: ['rust', 'rain', 'sepia', 'navy'], bar_diner: ['ember', 'bottle', 'violet', 'ochre'], school_classroom: ['rain', 'bottle', 'ochre', 'navy'], theater_opera: ['ember', 'violet', 'sepia', 'navy'], museum_gallery: ['sepia', 'bottle', 'rain', 'navy'], radio_station: ['ochre', 'violet', 'rust', 'navy'],
  forest: ['bottle', 'violet', 'rain', 'navy'], farm: ['sepia', 'rust', 'rain', 'navy'], field: ['ochre', 'sepia', 'rain', 'navy'], snow: ['navy', 'rust', 'clinic', 'violet'], mountain_pass: ['rain', 'violet', 'rust', 'navy'], desert: ['sepia', 'ember', 'ochre', 'navy'],
  jungle_island: ['bottle', 'ochre', 'violet', 'navy'], mine_cave: ['rust', 'ochre', 'ember', 'navy'], swamp: ['bottle', 'ochre', 'violet', 'navy'], graveyard: ['violet', 'bottle', 'rain', 'navy'], camp: ['ember', 'rust', 'sepia', 'navy'],
  ocean_ship: ['rust', 'violet', 'rain', 'navy'], ship_bridge: ['bottle', 'navy', 'clinic', 'ember'], ship_cabin: ['rust', 'ochre', 'sepia', 'navy'], harbour: ['bottle', 'violet', 'rain', 'navy'], lake: ['violet', 'clinic', 'rain', 'navy'], river: ['bottle', 'sepia', 'rain', 'navy'],
  river_bridge: ['ochre', 'violet', 'rain', 'navy'], beach: ['sepia', 'violet', 'rain', 'navy'], aquarium: ['clinic', 'violet', 'bottle', 'navy'], underwater: ['bottle', 'violet', 'clinic', 'navy'], lighthouse: ['rust', 'rain', 'violet', 'navy'], canoe_river: ['bottle', 'sepia', 'rain', 'navy'],
  // (camp, lighthouse and headland: never bottle)
  factory: ['rust', 'bottle', 'rain', 'ochre'], warehouse: ['navy', 'rust', 'rain', 'ochre'], forge_workshop: ['rust', 'ember', 'sepia', 'navy'], ice_house: ['clinic', 'navy', 'rain', 'violet'], tunnel_sewer: ['bottle', 'ember', 'ochre', 'navy'],
  power_station: ['bottle', 'clinic', 'ochre', 'ember'], stairs: ['violet', 'sepia', 'rain', 'navy'], highway: ['violet', 'navy', 'ochre', 'rain'], gas_station: ['violet', 'ochre', 'rain', 'bottle'], railway: ['rust', 'violet', 'rain', 'navy'],
  train_car: ['sepia', 'violet', 'bottle', 'navy'], bus_inside: ['navy', 'ochre', 'rain', 'violet'], rooftop: ['violet', 'ember', 'navy', 'rain'], space_station: ['clinic', 'ember', 'violet', 'navy'], void_space: ['violet', 'navy', 'ember', 'clinic'],
}));

/** the name of the mood a grade stands for */
export const moodOfGrade = (/** @type {string} */ grade) => MOOD_NAMES.find((n) => MOODS[n].grade === grade) ?? NEAR[grade] ?? 'navy';
/** the mood of a place: by name (o.mood), else by the grade. sure: the film asked for just this one (then it also sets the hour) @param {any} o @param {string} grade */
export function moodOf(o, grade) {
  const name = o.mood ?? moodOfGrade(grade), m = MOODS[name]; if (!m) throw new Error(`no mood "${name}" (have: ${MOOD_NAMES.join(' ')})`);
  return { ...m, name, sure: Boolean(o.mood) || m.grade === grade };
}
/** the moods of film number n: { main, second, relief }; those of film n + 1 are others @param {number} n */
export function filmMoods(n) { const a = MOOD_NAMES, N = a.length, i = ((Math.floor(n) * 4) % N + N) % N; return { main: a[i], second: a[(i + 3) % N], relief: a[(i + 6) % N] }; }
/** one of the four moods of a place, by a number (a film, a seed), not one of `not` @param {string} kind @param {number} n @param {string[]} [not] */
export function placeMood(kind, n, not = []) { const a = PLACE_MOODS[kind] ?? MOOD_NAMES, b = a.filter((m) => !not.includes(m)), c = b.length ? b : a; return c[((Math.floor(n) % c.length) + c.length) % c.length]; }
