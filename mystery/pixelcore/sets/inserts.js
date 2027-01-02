// @ts-check
// The table of macro close-ups, put together from closeups/*.js.

import { CLOSEUPS as papers } from './closeups/papers.js';
import { CLOSEUPS as devices } from './closeups/devices.js';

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
export const INSERTS = join({ papers, devices });
