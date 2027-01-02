// @ts-check
// The table of things, put together from things/*.js.

import { THINGS as indoor } from './things/indoor.js';
import { THINGS as institution } from './things/institution.js';
import { THINGS as outdoor } from './things/outdoor.js';
import { THINGS as industry } from './things/industry.js';

/** one table out of several; a kind may be there only once @param {Record<string, Record<string, any>>} parts */
function join(parts) {
  /** @type {Record<string, any>} */
  const out = {};
  for (const [file, table] of Object.entries(parts)) for (const [kind, def] of Object.entries(table)) {
    if (Object.hasOwn(out, kind)) throw new Error(`two kinds are called "${kind}" (${file} has the second)`);
    out[kind] = def;
  }
  return out;
}
export const OBJECTS = join({ indoor, institution, outdoor, industry });
