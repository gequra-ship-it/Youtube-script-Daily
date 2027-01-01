// @ts-check
// Where the large files go (the same rule as tools/store.py): the work drive when there is one, else the repo folder.
import fs from 'node:fs';
import path from 'node:path';
import { MYSTERY_ROOT } from './page_server.mjs';

const WORK = 'D:\\Mystery-Work';
const base = (/** @type {string} */ env, /** @type {string} */ name) => (process.env[env] ?? '').trim()
  || (process.platform === 'win32' && fs.existsSync('D:\\') ? path.join(WORK, name) : '');

/** @param {string} slug */
export function cacheDir(slug) { const b = base('MYSTERY_CACHE', 'cache'); return b ? path.join(b, slug) : path.join(MYSTERY_ROOT, 'videos', slug, '.cache'); }
export function outDir() { return base('MYSTERY_OUT', 'out') || path.join(MYSTERY_ROOT, 'out'); }
