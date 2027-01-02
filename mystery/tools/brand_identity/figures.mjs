// Listeners and guard out of the film's own people.js -> parts/*.png on the key colour ff00ff. node figures.mjs
// Not made here: head.png, mark_heads.png (createPortrait of people.js, heads of 54 and 24/26/28 dots, yaw .72, lamp from the right) and hand.png (handOf 'point' of closeups/papers.js, k .62), all of 2027-01-02.
// Those two functions are private in the film; the pictures stay as they are, so that his face never changes by itself.
import { canvas, png, SETS } from './raster.mjs';
import { installDomShim } from '../../pixelcore/scripts/node-run.mjs'; installDomShim('?x=1');
const P = await import(SETS + 'people.js');
const body = (c, o, at, n = 60) => { const q = P.createPerson(o); for (let i = 0; i < n; i++) q.update(1 / 60, { t: 1 + i / 60, hold: null, ...at }); q.draw(c.r); return q; };
let c = canvas(200, 140); body(c, { role: 'doctor', size: 128, seed: 4 }, { x: 60, groundY: 136, dir: 1, pose: 'write' }); body(c, { role: 'guard', size: 128, seed: 6 }, { x: 138, groundY: 136, dir: -1, pose: 'stand' }); png(c, 'watchers.png');
c = canvas(120, 80); for (const [x, pose] of [[30, 'point'], [90, 'stand']]) { body(c, { role: 'guard', size: 60, seed: 6 }, { x, groundY: 76, dir: 1, pose, hold: 'torch', torch: true }); } png(c, 'guard.png');
process.exit(0);
